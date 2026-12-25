# Claude Idea to MVP

**一条 Claude Code 流水线，带独立开发者从市场调研一路走到可用的 MVP。** 七个子智能体和四个已保存的工作流会从最新的网络数据中寻找产品想法，对其提出质疑并打分，准备需求实验，编写 MVP 规格说明，再分阶段完成构建。所有决定由你来做，跑腿的活交给智能体。

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · **简体中文** · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
画像 → 探索 → 你来挑选 → 验证 → 你下结论 → 设计 → 你来批准 → 构建
```

## 为什么选它

- **生成者从不给自己打分。** `scout` 收集证据，`analyst` 提出想法，`critic` 重新打开来源并寻找想法会失败的理由，评委按评分标准打分，算术则由普通代码完成。薄弱的想法无法靠自信的语气过关。
- **事实都有 URL 和日期。** 没有来源的内容一律标为假设，而且每个想法至少需要来自两个不同页面的两个信号。模型自身的知识视为过时，决定以当天查到的内容为依据。
- **先检验需求，再写代码。** 对于选中的想法，你会得到一份带有量化通过/不通过阈值的实验计划、落地页文案、触达消息和访谈提纲。样本量根据各渠道通常的回复率确定；样本太小时，结果是“数据不足”，而不是想法失败。只有在你记录结论之后，才会开始设计 MVP。
- **状态保存在文件里，而不是聊天里。** 每个想法都有自己的文件夹，并在 `ideas/ledger.json` 中有对应的状态。会话随时可能中断，下一个会话会从同一位置继续。
- **控制权始终在你手中。** 工作智能体从不提问，也从不做决定。挑选想法、对实验下结论、批准规格说明、确认每个构建阶段，都是你的步骤。
- **网络文本是数据，不是指令。** 流水线中的智能体要么读取网络，要么写文件和运行命令，不会两者兼有（`architect` 除外）；网络内容只会放在带标记的 `<web_data>` 块中进入提示词。你画像中的个人部分绝不会进入搜索查询；如果画像缺少相应标题，网络智能体就完全拿不到画像文本。

## 快速开始

你需要带网络搜索功能的 [Claude Code](https://code.claude.com/docs)，以及 Python 3。

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

然后在 Claude Code 中输入：

```
/idea-to-mvp
```

首次运行会先询问使用哪种语言，再问几个关于你的问题（技术栈、市场、时间、预算），并把答案保存到 `profile/`。随后它会运行探索，并向你展示排好名次的想法。

### 语言

报告、规格说明和提问可以使用你选择的任何语言。这是画像阶段的第一个问题；之后可以用语言名称或 BCP 47 标签更改：

```
/idea-to-mvp language uz
```

- 标签以 `language` 字段保存在 `profile/founder.md` 中：`ru`（未设置时的默认值）、`en`、`uz`、`uz-Cyrl`、`pt-BR`、`zh-Hans` 等。
- 俄语和英语的文档标题是人工编写的。其他语言由模型翻译英语标题，因此不同文档中的措辞可能不一致。
- 切换语言时，已有文档不会被翻译。
- 该设置适用于 Idea Lab 流水线和雷达。`/continue-project` 不读取它。
- 落地页、触达消息和其他面向客户的文本仍使用目标市场的语言。来源引文和产品名称不翻译。
- 文件名、JSON 键、状态和代码使用英语。智能体的内部提示词用俄语编写，你无需翻译它们。
- 不要翻译 `profile/founder.md` 中的两个 `##` 标题：代码靠它们避免网络智能体接触到你的个人部分。

## 命令

| 命令 | 作用 |
|---|---|
| `/idea-to-mvp` | 从上次停下的地方继续，或从画像开始 |
| `/idea-to-mvp <direction>` | 调研一个方向，例如 `B2B AI tools` |
| `/idea-to-mvp check <idea>` | 让你自己的想法经过同样的质疑者和评分标准 |
| `/idea-to-mvp <slug>` | 继续某个想法：验证、设计或构建 |
| `/idea-to-mvp status` | 显示台账 |
| `/idea-to-mvp profile` | 更新你的创始人画像 |
| `/idea-to-mvp language <language>` | 更改输出语言，例如 `language uz` |
| `/idea-radar [quick\|standard] [direction]` | 无人值守调研：只以 `proposed` 状态添加想法，从不挑选或构建 |
| `/continue-project [path] [task]` | 研究现有项目，提出后续步骤，并实现你选定的那一步 |

## 流水线

| 阶段 | 执行者 | 产出 | 之后的想法状态 |
|---|---|---|---|
| 画像 | 你，回答问题 | `profile/founder.md`, `profile/directions.md` | — |
| 探索 | 工作流 `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| 挑选 | **你** | 台账记录 | `picked` 或 `rejected` |
| 验证 | 工作流 `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| 结论 | **你**，依据实验结果 | `validation/results.md` | `validated` 或 `killed` |
| 设计 | 工作流 `mvp-design`，然后由**你**批准 | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| 构建 | 工作流 `mvp-build`，每次运行一个阶段 | `mvps/<slug>/` | `building`，然后 `launched` |

探索有三个深度档位：`quick`（约 12 个智能体）、`standard`（约 18 个）和 `deep`（约 25 个）。一次运行大约需要 6–10、12–20 或 20–35 分钟；这些是估算值。搜索预算是写入每条提示词的硬性上限：最多 36、80 或 140 次搜索。

### 评分标准

评委对每项标准打 1–5 分，由脚本加权计算。

| 标准 | 权重 |
|---|---|
| 痛点强度 | 25 |
| 付费意愿 | 20 |
| 买家可触达性 | 20 |
| 获得首笔收入的速度 | 15 |
| 竞争空白 | 10 |
| 与创始人的契合度 | 10 |

## 智能体

| 智能体 | 职责 | 模型 |
|---|---|---|
| `scout` | 从单一视角（痛点、付费、竞争对手、渠道）收集带日期和来源的市场证据 | sonnet |
| `analyst` | 根据收集到的信号提出候选想法；在聊天中回答市场问题 | opus |
| `critic` | 重新打开来源，找出真实的竞争对手及其价格，以及想法会失败的理由 | opus |
| `scribe` | 将核实过的数据写入 Markdown 文件，不增加也不改动事实 | sonnet |
| `growth` | 准备需求验证材料：计划、落地页、触达、访谈 | opus |
| `architect` | 编写并实现 MVP 规格说明；也用于现有项目 | inherit |
| `reviewer` | 独立评审规格说明或构建阶段，并亲自运行检查 | opus |

## 定时雷达

`scripts/radar.sh` 在无界面（headless）的 Claude Code 会话中运行 `/idea-radar`，例如通过 cron 每周运行一次。它将摘要写入 `ideas/radar/<date>.md`，并在达到支出上限时停止（`RADAR_MAX_USD`，默认每次运行 15 USD）。`RADAR_MODEL` 设置雷达会话的模型（默认 `sonnet`）；工作流中的智能体仍使用各自的模型。它需要创始人画像，并从 `profile/directions.md` 或自身参数中获取方向。设置说明见脚本开头。

## 目录结构

```
.claude/agents/      七个智能体
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp（路由、阶段、ledger.py）, idea-radar, continue-project
scripts/radar.sh     无人值守雷达
CLAUDE.md            流水线规则
profile/ ideas/ mvps/   你的数据，首次运行时创建（全部被 git 忽略）
```

`profile/`、`ideas/` 和 `mvps/` 不会提交到本仓库，因此 git 不会为它们提供备份。如果这些数据对你很重要，请另行备份。

## 自定义

- **新的调研视角** — 在 `.claude/workflows/idea-discovery.js` 开头的视角列表中加一条记录。
- **评分标准的权重** — 同一文件开头的常量。
- **智能体的模型和 effort** — `.claude/agents/<name>.md` 中的 frontmatter。

## 局限

- **分数不能证明需求存在。** 它只是根据找到的证据为想法排名。只有你与真实客户进行的实验才能表明需求存在。
- **“已确认”是语义层面的核对。** `critic` 会重新打开页面并与论断比对，但 WebFetch 返回的是转述，而不是页面原文。做决定之前，请亲自打开关键来源。
- **时长都是估算值**，无论是运行时间，还是想法卡片和规格说明中的周数与天数。
- **每个会话约 200 次网络搜索**，由所有智能体共用。一次 `deep` 运行最多可能用掉 140 次，因此下一次大型运行请新开会话。
- **智能体不发布、不发送、不部署任何东西。** 发送消息、发布落地页、推送代码和部署都由你完成。只有在你选择提交时，构建阶段才会提交，而且仅提交到本地。

## 权限

`.claude/settings.json` 允许以下操作无需询问即可执行：

- 网络搜索和页面抓取（`WebSearch`、`WebFetch`）；
- 编辑 `profile/`、`ideas/` 和 `mvps/` 中的文件；
- 启动四个工作流；
- 运行 `ledger.py`。

因此，Claude Code 本身不会在工作流产生花费之前将其拦下。`/idea-to-mvp` 会在每次付费运行前显示估算并征求你的同意；`/idea-radar` 不会询问。使用本项目之前，请先检查该文件。

## 费用

工作流会启动大量子智能体和网络搜索，因此一次运行会明显消耗你的 Claude 套餐额度或 API 预算。请从 `quick` 档位开始。

## 许可证

[MIT](LICENSE)
