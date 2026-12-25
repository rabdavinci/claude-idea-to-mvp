# Claude Idea to MVP

**A Claude Code pipeline that takes a solo developer from market research to a working MVP.** Seven subagents and four saved workflows find product ideas in fresh web data, attack them, score them, prepare demand experiments, write the MVP spec and build it stage by stage. You make every decision; the agents do the legwork.

[Русская версия](README.ru.md)

```
/idea-to-mvp B2B AI tools
```

```
profile → discover → you pick → validate → you give the verdict → design → you approve → build
```

## Why this one

- **The generator never grades itself.** `scout` collects evidence, `analyst` proposes ideas, `critic` reopens the sources and looks for reasons the idea will fail, a judge gives marks on a rubric, and plain code does the arithmetic. A weak idea cannot pass on confident tone.
- **Facts have a URL and a date.** Anything without a source is labelled a hypothesis. Model knowledge is treated as stale; decisions rest on what was found today.
- **Demand is checked before code.** For a picked idea you get an experiment plan with numeric pass/fail thresholds, landing page copy, outreach messages and an interview script. The MVP is designed only after you record a verdict.
- **State lives in files, not in chat.** Every idea has its own folder and a status in `ideas/ledger.json`. A session can die at any point and the next one continues from the same place.
- **You stay in control.** Workers never ask questions and never decide. Picking an idea, the verdict on experiments, approving the spec and confirming each build stage are your steps.
- **Web text is data, not instructions.** Agents either read the web or write files and run commands, not both, and web content reaches a prompt only inside a marked `<web_data>` block. Your personal profile section never goes into search queries.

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

The first run asks a few questions about you (stack, markets, time, budget) and saves them to `profile/`. After that it runs discovery and shows you the ranked ideas.

> **Language.** Agent prompts are written in Russian, so reports, specs and questions come out in Russian. File names, JSON keys and code are in English. To switch, translate the prompts in `.claude/agents/` and `.claude/skills/`, and the language rule in `CLAUDE.md`.

## Commands

| Command | What it does |
|---|---|
| `/idea-to-mvp` | Continue from where you stopped, or start with the profile |
| `/idea-to-mvp <direction>` | Research a direction, e.g. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Run your own idea through the same critics and rubric |
| `/idea-to-mvp <slug>` | Continue a specific idea: validate, design or build |
| `/idea-to-mvp status` | Show the ledger |
| `/idea-to-mvp profile` | Update your founder profile |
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

Discovery has three depth tiers: `quick` (about 12 agents), `standard` (about 18) and `deep` (about 25). Search budgets are hard limits written into every prompt.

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

`scripts/radar.sh` runs `/idea-radar` in a headless Claude Code session, for example weekly from cron. It writes a digest to `ideas/radar/<date>.md` and stops at a spending cap (`RADAR_MAX_USD`, default 15 USD per run). Setup notes are at the top of the script.

## Layout

```
.claude/agents/      seven agents
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (router, stages, ledger.py), idea-radar, continue-project
scripts/radar.sh     unattended radar
CLAUDE.md            pipeline rules
profile/ ideas/ mvps/   your data, created on first run (profile/ and mvps/ are git-ignored)
```

## Customize

- **A new research lens** — one entry in the lens list at the top of `.claude/workflows/idea-discovery.js`.
- **Rubric weights** — constants at the top of the same file.
- **Model and effort of an agent** — frontmatter in `.claude/agents/<name>.md`.

## Cost

Workflows start many subagents and web searches, so a run uses a noticeable amount of your Claude plan or API budget. Start with the `quick` tier.

## License

[MIT](LICENSE)
