#!/usr/bin/env python3
"""Idea Lab ledger: the only writer of ideas/ledger.json.

Run from the project root:

  ledger.py summary
  ledger.py list [--status S] [--json]
  ledger.py slugs
  ledger.py known
  ledger.py add --slug S --title T --one-liner O --direction D --run R
                [--score N] [--confidence C] [--verdict V] [--status proposed]
                [--next-action X] [--notes X] [--today YYYY-MM-DD]
  ledger.py set SLUG key=value [key=value ...] [--today YYYY-MM-DD]
  ledger.py show SLUG

--file PATH (before or after the command) replaces the default ideas/ledger.json,
which is resolved against the current directory.
Exit code 0 on success, 1 on any error (message on stderr). summary exits 0 whatever
state the files are in: a missing or broken ledger is reported as text.
Python 3.7+, standard library only.
"""

import argparse
import collections
import contextlib
import datetime
import json
import os
import re
import sys
import tempfile

try:
    import fcntl
except ImportError:  # no flock on this platform (Windows): writes go unlocked
    fcntl = None

DEFAULT_FILE = os.path.join("ideas", "ledger.json")
PROFILE_FILE = os.path.join("profile", "founder.md")
VERSION = 1
# The owner's output language is any BCP 47 tag (ru, uz-Cyrl, pt-BR, ...). Only its shape is
# checked, with the same pattern as in the workflows: the value goes into prompts.
DEFAULT_LANGUAGE = "ru"
LANGUAGE_RE = re.compile(r"[a-z]{2,3}(-[a-z0-9]{2,8}){0,3}", re.IGNORECASE | re.ASCII)

# Pipeline order; summary prints its counters in this order.
STATUSES = (
    "proposed", "picked", "rejected", "validating", "validated",
    "killed", "designed", "building", "launched", "parked",
)
# Fields `set` may change. id, slug, direction and created are fixed by `add`.
SETTABLE = (
    "status", "score", "confidence", "verdict", "next_action",
    "reason", "notes", "title", "one_liner", "run",
)
SUMMARY_COLUMNS = ("slug", "status", "score", "updated", "next_action")
LIST_COLUMNS = ("slug", "status", "score", "confidence", "verdict", "updated", "next_action", "title")
KNOWN_FIELDS = ("title", "one_liner", "status", "reason")
# The slug is also the folder name ideas/<slug>/ and a command-line argument.
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")


class LedgerError(Exception):
    """A problem the caller can fix: printed to stderr, exit code 1."""


class Parser(argparse.ArgumentParser):
    """argparse exits with code 2 on a usage error; this tool promises 1.

    Abbreviated flags are rejected: "--stat" must not silently mean "--status".
    Sub-commands are built from the same class, so the default covers them too.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault("allow_abbrev", False)
        super().__init__(*args, **kwargs)

    def error(self, message):
        self.print_usage(sys.stderr)
        raise LedgerError(message)


# ---------- values ----------

def today_or(value):
    """Return --today as YYYY-MM-DD, or the system date when it is not given."""
    if not value:
        return datetime.date.today().isoformat()
    try:
        return datetime.datetime.strptime(value.strip(), "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise LedgerError("дата --today должна быть в формате YYYY-MM-DD, получено {!r}".format(value))


def clean(field, value):
    """Validate one field value from the command line; return what goes into the file."""
    value = (value or "").strip()
    if field == "score":
        if value.lower() in ("", "null", "none", "-"):
            return None  # not scored yet
        try:
            number = float(value)
        except ValueError:
            number = float("nan")
        if not 0 <= number <= 100:  # NaN fails this check too
            raise LedgerError("score должен быть числом от 0 до 100, получено {!r}".format(value))
        return int(number) if number == int(number) else number
    if field == "status":
        value = value.lower()
        if value not in STATUSES:
            raise LedgerError("неизвестный статус {!r}; допустимые: {}".format(value, ", ".join(STATUSES)))
    if field == "title" and not value:
        raise LedgerError("title не может быть пустым")
    return value


def unique_slug(slug, taken):
    """Return slug, or slug-2, slug-3, ... when it is already in the ledger."""
    candidate, number = slug, 1
    while candidate in taken:
        number += 1
        candidate = "{}-{}".format(slug, number)
    return candidate


# ---------- file ----------

def empty_ledger():
    return {"version": VERSION, "ideas": []}


def ledger_dir(path):
    return os.path.dirname(os.path.abspath(path))


def load(path):
    """Read the ledger. A missing or empty file is an empty ledger; a broken one is an error."""
    try:
        with open(path, "r", encoding="utf-8-sig") as handle:
            text = handle.read()
        data = json.loads(text) if text.strip() else empty_ledger()
    except FileNotFoundError:
        return empty_ledger()
    except ValueError as exc:  # not UTF-8 or not JSON
        raise LedgerError("{} повреждён: {}".format(path, exc))
    ideas = data.get("ideas") if isinstance(data, dict) else None
    if not isinstance(ideas, list):
        raise LedgerError("{} повреждён: нужен объект с массивом ideas".format(path))
    for idea in ideas:
        if not isinstance(idea, dict) or not isinstance(idea.get("slug"), str) or not idea["slug"]:
            raise LedgerError("{} повреждён: у каждой идеи должен быть slug".format(path))
    if data.setdefault("version", VERSION) != VERSION:
        raise LedgerError("{}: версия {!r} не поддерживается, нужна {}".format(path, data["version"], VERSION))
    return data


def save(path, data):
    """Write atomically: a temp file in the same directory, then os.replace."""
    payload = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=ledger_dir(path), prefix=".ledger-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp, 0o644)  # mkstemp creates 0600; the ledger is an ordinary project file
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


@contextlib.contextmanager
def write_lock(path):
    """Serialise read-modify-write cycles with an exclusive lock on the ledger directory.

    The cron radar and an interactive session can write at the same moment;
    without the lock the slower one would silently drop the other's update.
    """
    directory = ledger_dir(path)
    if fcntl is None or not os.path.isdir(directory):
        yield  # nothing to lock: no flock here, or no ledger yet
        return
    fd = os.open(directory, os.O_RDONLY)
    try:
        with contextlib.suppress(OSError):  # a filesystem without flock: go on unlocked
            fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)  # closing the descriptor releases the lock


def find(data, slug):
    for idea in data["ideas"]:
        if idea["slug"] == slug:
            return idea
    raise LedgerError("в реестре нет идеи со слагом {!r} (все слаги: ledger.py slugs)".format(slug))


# ---------- output ----------

def newest_first(ideas):
    """Most recently updated first; ideas updated on the same day: last added first."""
    indexed = sorted(enumerate(ideas), key=lambda pair: (str(pair[1].get("updated") or ""), pair[0]), reverse=True)
    return [idea for _, idea in indexed]


def cell(value):
    """One table cell: a single line, '-' for an empty value."""
    text = "" if value is None else " ".join(str(value).split())
    return text or "-"


def table(columns, ideas):
    rows = [list(columns)] + [[cell(idea.get(column)) for column in columns] for idea in ideas]
    widths = [max(len(row[index]) for row in rows) for index in range(len(columns))]
    return "\n".join(
        " | ".join(text.ljust(width) for text, width in zip(row, widths)).rstrip()
        for row in rows
    )


# ---------- profile ----------

def frontmatter_value(text, key):
    """Return a scalar from the YAML frontmatter at the very top of text, '' when there is none."""
    lines = text.splitlines()
    if not lines or lines[0].rstrip() != "---":
        return ""
    found = ""
    for line in lines[1:]:
        if line.rstrip() == "---":
            return found
        name, separator, value = line.partition(":")
        if separator and name.strip() == key:
            found = re.split(r"\s#", value, maxsplit=1)[0].strip().strip("'\"").strip()
    return ""  # never closed: not a frontmatter


def language_tag(value):
    """Return a well-formed tag in its usual case (uz-Cyrl, pt-BR), '' for anything else."""
    value = value.strip().replace("_", "-")
    if not LANGUAGE_RE.fullmatch(value):
        return ""
    first, *rest = value.lower().split("-")
    for index, part in enumerate(rest):
        if part.isalpha() and len(part) == 4:
            rest[index] = part.capitalize()  # script
        elif part.isalpha() and len(part) == 2:
            rest[index] = part.upper()  # region
    return "-".join([first] + rest)


def language_line():
    """The summary line with the output language; anything missing or malformed means the default."""
    try:
        with open(PROFILE_FILE, "r", encoding="utf-8-sig") as handle:
            value = frontmatter_value(handle.read(), "language")
    except FileNotFoundError:
        problem = "профиля нет"
    except (OSError, UnicodeError) as exc:
        problem = "профиль не читается: {}".format(exc)
    else:
        tag = language_tag(value)
        if tag:
            return "Язык: {}".format(tag)
        if value:
            problem = "в профиле указан {!r}, это не тег языка вида en, uz-Cyrl, pt-BR".format(value[:40])
        else:
            problem = "в профиле язык не указан"
    return "Язык: {} (по умолчанию: {})".format(DEFAULT_LANGUAGE, problem)


# ---------- commands ----------

def cmd_summary(args):
    if os.path.isfile(PROFILE_FILE):
        lines = ["Профиль основателя: есть ({})".format(PROFILE_FILE)]
    else:
        lines = ["Профиль основателя: нет ({} не найден; создаётся командой /idea-to-mvp profile)".format(PROFILE_FILE)]
    lines.append(language_line())
    try:
        ideas = newest_first(load(args.file)["ideas"])
        if ideas:
            counts = collections.Counter(cell(idea.get("status")) for idea in ideas)
            order = [s for s in STATUSES if s in counts] + sorted(s for s in counts if s not in STATUSES)
            lines.append("Идей в реестре: {} ({})".format(len(ideas), args.file))
            lines.append("По статусам: " + ", ".join("{} {}".format(s, counts[s]) for s in order))
            lines.append("")
            lines.append(table(SUMMARY_COLUMNS, ideas))
        else:
            lines.append("Реестр пуст: в {} пока нет идей".format(args.file))
    except Exception as exc:  # summary opens every run and must not fail: report the problem as text
        lines.append("Реестр не читается: {}".format(exc))
    print("\n".join(lines))
    return 0


def cmd_list(args):
    ideas = newest_first(load(args.file)["ideas"])
    status = clean("status", args.status) if args.status else None
    if status:
        ideas = [idea for idea in ideas if idea.get("status") == status]
    if args.json:
        print(json.dumps(ideas, ensure_ascii=False, indent=2))
    elif ideas:
        print(table(LIST_COLUMNS, ideas))
    else:
        print("Идей со статусом {} нет".format(status) if status else "Реестр пуст")
    return 0


def cmd_slugs(args):
    print(json.dumps([idea["slug"] for idea in load(args.file)["ideas"]], ensure_ascii=False))
    return 0


def cmd_known(args):
    ideas = newest_first(load(args.file)["ideas"])
    print(json.dumps([{key: idea.get(key) or "" for key in KNOWN_FIELDS} for idea in ideas], ensure_ascii=False))
    return 0


def cmd_add(args):
    if not SLUG_RE.match(args.slug):
        raise LedgerError(
            "slug {!r} не подходит: только латинские строчные буквы, цифры и дефис, "
            "начинается с буквы или цифры, не длиннее 64 символов".format(args.slug)
        )
    today = today_or(args.today)
    fields = {}  # validated before anything is created on disk
    for name in ("title", "one_liner", "direction", "run", "status", "score", "confidence", "verdict"):
        fields[name] = clean(name, getattr(args, name))
    fields["created"] = today
    fields["updated"] = today
    fields["next_action"] = clean("next_action", args.next_action)
    fields["reason"] = ""
    fields["notes"] = clean("notes", args.notes)

    os.makedirs(ledger_dir(args.file), exist_ok=True)
    with write_lock(args.file):
        data = load(args.file)
        slug = unique_slug(args.slug, {idea["slug"] for idea in data["ideas"]})
        record = {"id": "{}-{}".format(today, slug), "slug": slug}
        record.update(fields)
        data["ideas"].append(record)
        save(args.file, data)
    if slug != args.slug:
        print("Слаг {} уже занят, идея записана как {}".format(args.slug, slug), file=sys.stderr)
    print(slug)
    return 0


def cmd_set(args):
    updates = {}  # every pair is validated before the file is touched
    for pair in args.pairs:
        key, separator, value = pair.partition("=")
        key = key.strip().replace("-", "_")
        if not separator:
            raise LedgerError("ожидается key=value, получено {!r}".format(pair))
        if key not in SETTABLE:
            raise LedgerError("поле {!r} менять нельзя; допустимые: {}".format(key, ", ".join(SETTABLE)))
        updates[key] = clean(key, value)
    today = today_or(args.today)
    with write_lock(args.file):
        data = load(args.file)
        idea = find(data, args.slug)
        idea.update(updates)
        idea["updated"] = today
        save(args.file, data)
    changes = ", ".join("{}={}".format(key, cell(value)) for key, value in updates.items())
    print("{}: {}, updated={}".format(args.slug, changes, today))
    return 0


def cmd_show(args):
    print(json.dumps(find(load(args.file), args.slug), ensure_ascii=False, indent=2))
    return 0


COMMANDS = {
    "summary": cmd_summary,
    "list": cmd_list,
    "slugs": cmd_slugs,
    "known": cmd_known,
    "add": cmd_add,
    "set": cmd_set,
    "show": cmd_show,
}


def build_parser():
    file_help = "путь к реестру (по умолчанию {} от текущей папки)".format(DEFAULT_FILE)
    today_help = "дата записи (по умолчанию системная)"
    # --file works before and after the command: SUPPRESS keeps the sub-command
    # copy from overwriting a value that was given before the command.
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--file", default=argparse.SUPPRESS, metavar="PATH", help=file_help)

    parser = Parser(prog="ledger.py", description="Реестр идей Idea Lab: единственный способ менять ideas/ledger.json.")
    parser.add_argument("--file", default=DEFAULT_FILE, metavar="PATH", help=file_help)
    commands = parser.add_subparsers(dest="command", metavar="команда")
    commands.required = True

    commands.add_parser("summary", parents=[common], help="есть ли профиль, язык, счётчики по статусам, строка на идею")

    sub = commands.add_parser("list", parents=[common], help="таблица идей или JSON")
    sub.add_argument("--status", help="только идеи с этим статусом")
    sub.add_argument("--json", action="store_true", help="полные записи в JSON")

    commands.add_parser("slugs", parents=[common], help="JSON-массив слагов (аргумент taken_slugs)")
    commands.add_parser("known", parents=[common], help="JSON-массив {title, one_liner, status, reason} (аргумент known_ideas)")

    sub = commands.add_parser("add", parents=[common], help="добавить идею; печатает итоговый slug")
    for flag in ("--slug", "--title", "--one-liner", "--direction", "--run"):
        sub.add_argument(flag, required=True)
    sub.add_argument("--score", help="число от 0 до 100")
    sub.add_argument("--confidence", default="")
    sub.add_argument("--verdict", default="")
    sub.add_argument("--status", default="proposed", help=" | ".join(STATUSES))
    sub.add_argument("--next-action", default="")
    sub.add_argument("--notes", default="")
    sub.add_argument("--today", metavar="YYYY-MM-DD", help=today_help)

    sub = commands.add_parser("set", parents=[common], help="изменить поля идеи")
    sub.add_argument("slug")
    sub.add_argument("pairs", nargs="+", metavar="key=value", help="поля: " + ", ".join(SETTABLE))
    sub.add_argument("--today", metavar="YYYY-MM-DD", help=today_help)

    sub = commands.add_parser("show", parents=[common], help="полная запись идеи в JSON")
    sub.add_argument("slug")
    return parser


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):  # UTF-8 whatever the locale is: cron runs with LANG unset
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        args = build_parser().parse_args(argv)
        return COMMANDS[args.command](args)
    except (LedgerError, OSError, UnicodeError) as exc:
        print("Ошибка: {}".format(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
