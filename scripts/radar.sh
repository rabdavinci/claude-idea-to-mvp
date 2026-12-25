#!/usr/bin/env bash
#
# radar.sh - unattended Idea Lab radar.
#
# Runs the /idea-radar skill in a headless Claude Code session, saves the JSON
# result to ideas/radar/logs/<date>.json and exits non-zero when the run failed.
# The skill adds the ideas it finds to the ledger as "proposed" and writes the
# digest ideas/radar/<date>.md. It never picks an idea and never builds anything.
#
# Usage (the arguments go to the skill unchanged):
#   scripts/radar.sh                       quick tier, directions from profile/directions.md
#   scripts/radar.sh standard              standard tier, same directions
#   scripts/radar.sh quick B2B AI tools    one explicit direction
#
# Environment:
#   RADAR_MODEL       model of the radar session (default sonnet), an alias or a
#                     full name. Without it the run would use the owner's default
#                     model, often the most expensive one. The workflow agents
#                     keep the models set for them, whatever this value is.
#   RADAR_MAX_USD     spending cap for one run in USD (default 15). A run that
#                     reaches the cap stops early and is reported as failed.
#   RADAR_BG_WAIT_MS  how long the headless session may wait for a background
#                     workflow, in milliseconds (default 3600000 = 60 minutes).
#
# Example crontab line (crontab -e), every Monday at 09:07 local time:
#   7 9 * * 1 "$HOME/Projects/agents/scripts/radar.sh" >> "$HOME/Library/Logs/idea-radar.log" 2>&1
#
# Notes for cron:
#   - The Mac must be awake at that time: cron does not wake a sleeping machine
#     and does not repeat a missed run.
#   - cron may be unable to read the keychain entry that holds the Claude Code
#     sign-in. If the log shows an authentication error, run "claude setup-token"
#     once in a terminal and put the token on its own line above the schedule
#     line in the crontab:  CLAUDE_CODE_OAUTH_TOKEN=<token>

set -euo pipefail

# cron starts with PATH=/usr/bin:/bin, so add the usual install locations of claude.
export PATH="$PATH:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin"

# Project root = the parent directory of this script.
root="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

if [ ! -f .claude/skills/idea-radar/SKILL.md ]; then
  echo "radar: $root is not the Idea Lab project root (.claude/skills/idea-radar/SKILL.md is missing)" >&2
  exit 1
fi
if ! command -v claude >/dev/null 2>&1; then
  echo "radar: claude not found in PATH=$PATH" >&2
  exit 1
fi

# By default a headless session stops waiting for background work after 10 minutes.
# The discovery workflow runs in the background and takes longer, so raise the ceiling.
export CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS="${RADAR_BG_WAIT_MS:-3600000}"

today="$(date +%F)"
log_dir="ideas/radar/logs"
log_file="$log_dir/$today.json"
mkdir -p "$log_dir"

prompt="/idea-radar"
if [ "$#" -gt 0 ]; then
  prompt="/idea-radar $*"
fi

echo "radar: $(date '+%F %T') starting: $prompt"

# dontAsk denies everything that is not on the allow list instead of waiting for an answer.
claude_status=0
claude -p "$prompt" \
  --model "${RADAR_MODEL:-sonnet}" \
  --permission-mode dontAsk \
  --allowedTools "Workflow,WebSearch,WebFetch,Read,Write,Edit,Glob,Grep,Bash(python3 .claude/skills/idea-to-mvp/scripts/ledger.py *)" \
  --max-budget-usd "${RADAR_MAX_USD:-15}" \
  --output-format json \
  < /dev/null > "$log_file" || claude_status=$?

# The exit code alone is not enough: an API error can end the run with exit code 0
# and "is_error": true in the JSON result. The result text may be in any language, so print
# it as UTF-8 whatever the locale is.
PYTHONIOENCODING=utf-8 python3 - "$log_file" "$claude_status" <<'PY'
import json
import sys

path = sys.argv[1]
claude_status = int(sys.argv[2])

try:
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
except (OSError, ValueError) as exc:
    sys.exit("radar: no JSON result in %s (claude exit code %d): %s" % (path, claude_status, exc))

# One result object is expected; with verbose output it is a list of events.
if isinstance(data, list):
    results = [item for item in data if isinstance(item, dict) and item.get("type") == "result"]
    data = results[-1] if results else None
if not isinstance(data, dict) or not data:
    sys.exit("radar: no result object in %s (claude exit code %d)" % (path, claude_status))

text = str(data.get("result") or "").strip()
subtype = data.get("subtype") or "success"
cost = data.get("total_cost_usd")
cost_text = "$%.2f" % cost if isinstance(cost, (int, float)) else "unknown"

if data.get("is_error") or subtype != "success" or claude_status != 0:
    sys.stderr.write(
        "radar: run failed (is_error=%s, subtype=%s, claude exit code %d, cost %s), see %s\n"
        % (data.get("is_error"), subtype, claude_status, cost_text, path)
    )
    if text:
        sys.stderr.write(text + "\n")
    sys.exit(1)

print("radar: ok, cost %s, result saved to %s" % (cost_text, path))
if text:
    print(text)
PY

digest="ideas/radar/$today.md"
if [ ! -f "$digest" ]; then
  echo "radar: warning: $digest was not written; the result above says why" >&2
fi
