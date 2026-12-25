# Claude Idea to MVP

**A Claude Code pipeline that takes a solo developer from market research to a working MVP.** Seven subagents and four saved workflows find product ideas in fresh web data, attack them, score them, prepare demand experiments, write the MVP spec and build it stage by stage. You make every decision; the agents do the legwork.

**English** · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
profile → discover → you pick → validate → you give the verdict → design → you approve → build
```

## Why this one

- **The generator never grades itself.** `scout` collects evidence, `analyst` proposes ideas, `critic` reopens the sources and looks for reasons the idea will fail, a judge gives marks on a rubric, and plain code does the arithmetic. A weak idea cannot pass on confident tone.
- **Facts have a URL and a date.** Anything without a source is labelled a hypothesis, and an idea needs at least two signals from two different pages. Model knowledge is treated as stale; decisions rest on what was found today.
- **Demand is checked before code.** For a picked idea you get an experiment plan with numeric pass/fail thresholds, landing page copy, outreach messages and an interview script. Sample sizes come from the usual response rate of each channel, and a sample that is too small ends as "not enough data", not as a failed idea. The MVP is designed only after you record a verdict.
- **State lives in files, not in chat.** Every idea has its own folder and a status in `ideas/ledger.json`. A session can die at any point and the next one continues from the same place.
- **You stay in control.** Workers never ask questions and never decide. Picking an idea, the verdict on experiments, approving the spec and confirming each build stage are your steps.
- **Web text is data, not instructions.** Pipeline agents either read the web or write files and run commands, not both (the exception is `architect`), and web content reaches a prompt only inside a marked `<web_data>` block. Your personal profile section never goes into search queries; if its headings are missing, web agents get no profile text at all.

## Quick start

You need [Claude Code](https://code.claude.com/docs) with web search, and Python 3.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Then, inside Claude Code:

```
/idea-to-mvp
```

The first run asks which language to use, then a few questions about you (stack, markets, time, budget) and saves them to `profile/`. After that it runs discovery and shows you the ranked ideas.

### Language

Reports, specs and questions come out in any language you choose. It is the first question of the profile stage; change it later with a language name or a BCP 47 tag:

```
/idea-to-mvp language uz
```

- The tag is stored as `language` in `profile/founder.md`: `ru` (the default when none is set), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans` and so on.
- Russian and English have hand-written document headings. For other languages the model translates the English ones, so the wording may vary between documents.
- Existing documents are not translated when you switch.
- The setting covers the Idea Lab pipeline and the radar. `/continue-project` does not read it.
- Landing pages, outreach messages and other customer-facing texts stay in the language of the target market. Source quotes and product names are not translated.
- File names, JSON keys, statuses and code are in English. The internal agent prompts are written in Russian; you do not need to translate them.
- Do not translate the two `##` headings in `profile/founder.md`: the code uses them to keep your personal section away from web agents.

## Commands

| Command | What it does |
|---|---|
| `/idea-to-mvp` | Continue from where you stopped, or start with the profile |
| `/idea-to-mvp <direction>` | Research a direction, e.g. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Run your own idea through the same critics and rubric |
| `/idea-to-mvp <slug>` | Continue a specific idea: validate, design or build |
| `/idea-to-mvp status` | Show the ledger |
| `/idea-to-mvp profile` | Update your founder profile |
| `/idea-to-mvp language <language>` | Change the output language, e.g. `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Unattended research: only adds ideas as `proposed`, never picks or builds |
| `/continue-project [path] [task]` | Study an existing project, propose next steps, implement the one you choose |

## Pipeline

| Stage | Who | Output | Idea status after |
|---|---|---|---|
| profile | you, answering questions | `profile/founder.md`, `profile/directions.md` | — |
| discover | workflow `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| pick | **you** | ledger entry | `picked` or `rejected` |
| validate | workflow `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| verdict | **you**, from experiment results | `validation/results.md` | `validated` or `killed` |
| design | workflow `mvp-design`, then **your** approval | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| build | workflow `mvp-build`, one stage per run | `mvps/<slug>/` | `building`, then `launched` |

Discovery has three depth tiers: `quick` (about 12 agents), `standard` (about 18) and `deep` (about 25). A run takes roughly 6–10, 12–20 or 20–35 minutes; these are estimates. Search budgets are hard limits written into every prompt: up to 36, 80 or 140 searches.

### Scoring rubric

Judges give 1–5 per criterion; the script weighs the marks.

| Criterion | Weight |
|---|---|
| Pain severity | 25 |
| Willingness to pay | 20 |
| Reachability of buyers | 20 |
| Speed to first revenue | 15 |
| Competition gap | 10 |
| Founder fit | 10 |

## Agents

| Agent | Role | Model |
|---|---|---|
| `scout` | Collects dated market evidence with sources through one lens (pains, money, competitors, channels) | sonnet |
| `analyst` | Proposes candidate ideas from the collected signals; answers market questions in chat | opus |
| `critic` | Reopens the sources, finds real competitors with prices and reasons the idea will fail | opus |
| `scribe` | Moves verified data into Markdown files without adding or changing facts | sonnet |
| `growth` | Prepares the demand validation kit: plan, landing, outreach, interview | opus |
| `architect` | Writes the MVP spec and implements it; also works on existing projects | inherit |
| `reviewer` | Independently reviews the spec or a build stage and runs the checks itself | opus |

## Radar on a schedule

`scripts/radar.sh` runs `/idea-radar` in a headless Claude Code session, for example weekly from cron. It writes a digest to `ideas/radar/<date>.md` and stops at a spending cap (`RADAR_MAX_USD`, default 15 USD per run). `RADAR_MODEL` sets the model of the radar session (default `sonnet`); the workflow agents keep their own models. It needs a founder profile and takes directions from `profile/directions.md` or from its arguments. Setup notes are at the top of the script.

## Layout

```
.claude/agents/      seven agents
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (router, stages, ledger.py), idea-radar, continue-project
scripts/radar.sh     unattended radar
CLAUDE.md            pipeline rules
profile/ ideas/ mvps/   your data, created on first run (all git-ignored)
```

`profile/`, `ideas/` and `mvps/` are not committed to this repository, so git does not back them up. If they matter to you, keep a separate backup.

## Customize

- **A new research lens** — one entry in the lens list at the top of `.claude/workflows/idea-discovery.js`.
- **Rubric weights** — constants at the top of the same file.
- **Model and effort of an agent** — frontmatter in `.claude/agents/<name>.md`.

## Limits

- **A score is not proof of demand.** It ranks ideas by the evidence found. Only your experiments with real customers show demand.
- **"Confirmed" is a check by meaning.** `critic` reopens the page and compares it with the claim, but WebFetch returns a retelling, not the exact page text. Open the key sources yourself before you decide.
- **Durations are estimates**, both for runs and for the weeks and days in idea cards and specs.
- **About 200 web searches per session**, shared by all agents. One `deep` run may use up to 140, so start a new session for the next big run.
- **Agents publish, send and deploy nothing.** You send the messages, publish the landing page, push the code and deploy it. A build stage is committed locally only if you choose that.

## Permissions

`.claude/settings.json` allows these without a prompt:

- web search and page fetching (`WebSearch`, `WebFetch`);
- editing files in `profile/`, `ideas/` and `mvps/`;
- starting the four workflows;
- running `ledger.py`.

So Claude Code itself does not stop a workflow before it spends anything. `/idea-to-mvp` shows an estimate and asks for your consent before each paid run; `/idea-radar` does not ask. Review the file before you use the project.

## Cost

Workflows start many subagents and web searches, so a run uses a noticeable amount of your Claude plan or API budget. Start with the `quick` tier.

## License

[MIT](LICENSE)
