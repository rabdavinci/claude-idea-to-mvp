# Claude Idea to MVP

**혼자 일하는 개발자를 시장 리서치부터 동작하는 MVP까지 이끄는 Claude Code 파이프라인입니다.** 일곱 개의 서브에이전트와 네 개의 저장된 워크플로가 최신 웹 데이터에서 제품 아이디어를 찾고, 비판하고, 점수를 매기고, 수요 실험을 준비하고, MVP 명세를 작성해 단계별로 구축합니다. 모든 결정은 사용자가 내리고, 발품은 에이전트가 팝니다.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · **한국어**

```
/idea-to-mvp B2B AI tools
```

```
프로필 → 탐색 → 사용자가 선택 → 검증 → 사용자가 판정 → 설계 → 사용자가 승인 → 구축
```

## 왜 이 프로젝트인가

- **생성자는 절대 스스로를 채점하지 않습니다.** `scout`가 근거를 모으고, `analyst`가 아이디어를 제안하고, `critic`이 출처를 다시 열어 아이디어가 실패할 이유를 찾고, 심사자가 평가 기준표에 따라 점수를 주며, 계산은 일반 코드가 합니다. 약한 아이디어가 자신 있는 말투만으로 통과할 수는 없습니다.
- **사실에는 URL과 날짜가 있습니다.** 출처가 없는 내용은 모두 가설로 표시되며, 아이디어에는 서로 다른 두 페이지에서 나온 신호가 최소 두 개 필요합니다. 모델의 지식은 오래된 것으로 취급하고, 결정은 당일 찾은 내용을 근거로 합니다.
- **코드보다 수요를 먼저 확인합니다.** 선택한 아이디어마다 수치로 된 합격/불합격 기준이 있는 실험 계획, 랜딩 페이지 문구, 아웃리치 메시지, 인터뷰 스크립트를 받습니다. 표본 크기는 채널별 통상 응답률로 정하며, 표본이 너무 작으면 아이디어 실패가 아니라 "데이터 부족"으로 끝납니다. MVP는 사용자가 판정을 기록한 뒤에만 설계합니다.
- **상태는 채팅이 아니라 파일에 있습니다.** 아이디어마다 전용 폴더와 `ideas/ledger.json`에 기록된 상태가 있습니다. 세션이 언제 끊기더라도 다음 세션이 같은 지점에서 이어 갑니다.
- **통제권은 사용자에게 있습니다.** 워커는 절대 질문하지도, 결정하지도 않습니다. 아이디어 선택, 실험에 대한 판정, 명세 승인, 각 구축 단계의 확인은 사용자의 몫입니다.
- **웹 텍스트는 지시가 아니라 데이터입니다.** 파이프라인 에이전트는 웹을 읽거나, 파일을 쓰고 명령을 실행하거나 둘 중 하나만 하며(예외는 `architect`), 웹 콘텐츠는 표시된 `<web_data>` 블록 안에서만 프롬프트에 들어갑니다. 프로필의 개인 정보 섹션은 검색 쿼리에 절대 들어가지 않습니다. 프로필에 해당 제목이 없으면 웹 에이전트는 프로필 텍스트를 전혀 받지 못합니다.

## 빠른 시작

웹 검색을 사용할 수 있는 [Claude Code](https://code.claude.com/docs)와 Python 3이 필요합니다.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

그런 다음 Claude Code 안에서 실행합니다.

```
/idea-to-mvp
```

첫 실행에서는 사용할 언어를 먼저 묻고, 이어서 사용자에 관한 몇 가지 질문(기술 스택, 시장, 시간, 예산)을 한 뒤 답변을 `profile/`에 저장합니다. 그다음 탐색을 실행하고 순위가 매겨진 아이디어를 보여 줍니다.

### 언어

보고서, 명세, 질문은 선택한 어떤 언어로든 나옵니다. 언어는 프로필 단계의 첫 질문이며, 나중에 언어 이름이나 BCP 47 태그로 바꿀 수 있습니다.

```
/idea-to-mvp language uz
```

- 태그는 `profile/founder.md`에 `language`로 저장됩니다. 값은 `ru`(설정하지 않았을 때의 기본값), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans` 등입니다.
- 러시아어와 영어의 문서 제목은 사람이 직접 작성했습니다. 다른 언어에서는 모델이 영어 제목을 번역하므로 문서마다 표현이 다를 수 있습니다.
- 언어를 바꿔도 기존 문서는 번역되지 않습니다.
- 이 설정은 Idea Lab 파이프라인과 레이더에 적용됩니다. `/continue-project`는 이 설정을 읽지 않습니다.
- 랜딩 페이지, 아웃리치 메시지 등 고객에게 보이는 텍스트는 목표 시장의 언어를 유지합니다. 출처 인용문과 제품 이름은 번역하지 않습니다.
- 파일 이름, JSON 키, 상태, 코드는 영어입니다. 에이전트 내부 프롬프트는 러시아어로 작성되어 있으며, 번역할 필요는 없습니다.
- `profile/founder.md`에 있는 두 개의 `##` 제목은 번역하지 마세요. 코드가 이 제목을 이용해 개인 정보 섹션이 웹 에이전트에 전달되지 않게 합니다.

## 명령어

| 명령어 | 기능 |
|---|---|
| `/idea-to-mvp` | 멈춘 지점부터 이어 가거나 프로필부터 시작 |
| `/idea-to-mvp <direction>` | 방향 리서치, 예: `B2B AI tools` |
| `/idea-to-mvp check <idea>` | 내 아이디어를 같은 비판자와 평가 기준표로 검토 |
| `/idea-to-mvp <slug>` | 특정 아이디어 이어 가기: 검증, 설계 또는 구축 |
| `/idea-to-mvp status` | 원장 표시 |
| `/idea-to-mvp profile` | 창업자 프로필 업데이트 |
| `/idea-to-mvp language <language>` | 출력 언어 변경, 예: `language uz` |
| `/idea-radar [quick\|standard] [direction]` | 무인 리서치: 아이디어를 `proposed`로 추가만 하며, 절대 선택하거나 구축하지 않음 |
| `/continue-project [path] [task]` | 기존 프로젝트를 살펴보고 다음 작업을 제안한 뒤 사용자가 고른 것을 구현 |

## 파이프라인

| 단계 | 담당 | 결과물 | 이후 아이디어 상태 |
|---|---|---|---|
| 프로필 | 사용자, 질문에 답변 | `profile/founder.md`, `profile/directions.md` | — |
| 탐색 | 워크플로 `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| 선택 | **사용자** | 원장 항목 | `picked` 또는 `rejected` |
| 검증 | 워크플로 `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| 판정 | **사용자**, 실험 결과를 바탕으로 | `validation/results.md` | `validated` 또는 `killed` |
| 설계 | 워크플로 `mvp-design`, 이후 **사용자** 승인 | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| 구축 | 워크플로 `mvp-build`, 실행당 한 단계 | `mvps/<slug>/` | `building`, 이후 `launched` |

탐색에는 세 가지 깊이 등급이 있습니다: `quick`(에이전트 약 12개), `standard`(약 18개), `deep`(약 25개). 한 번 실행하는 데 각각 대략 6–10분, 12–20분, 20–35분이 걸리며, 이는 추정치입니다. 검색 예산은 모든 프롬프트에 명시된 엄격한 상한으로, 각각 최대 36회, 80회, 140회입니다.

### 평가 기준표

심사자가 기준마다 1–5점을 주고, 스크립트가 점수에 가중치를 적용합니다.

| 기준 | 가중치 |
|---|---|
| 문제의 심각성 | 25 |
| 지불 의사 | 20 |
| 구매자 접근성 | 20 |
| 첫 매출까지의 속도 | 15 |
| 경쟁의 빈틈 | 10 |
| 창업자 적합성 | 10 |

## 에이전트

| 에이전트 | 역할 | 모델 |
|---|---|---|
| `scout` | 하나의 관점(문제, 돈, 경쟁사, 채널)에서 날짜와 출처가 있는 시장 근거를 수집 | sonnet |
| `analyst` | 수집한 신호를 바탕으로 후보 아이디어를 제안하고, 채팅에서 시장 관련 질문에 답변 | opus |
| `critic` | 출처를 다시 열어 실제 경쟁사와 가격, 아이디어가 실패할 이유를 찾아냄 | opus |
| `scribe` | 사실을 추가하거나 바꾸지 않고 검증된 데이터를 Markdown 파일로 옮김 | sonnet |
| `growth` | 수요 검증 키트 준비: 계획, 랜딩 페이지, 아웃리치, 인터뷰 | opus |
| `architect` | MVP 명세를 작성하고 구현하며, 기존 프로젝트 작업도 담당 | inherit |
| `reviewer` | 명세나 구축 단계를 독립적으로 검토하고 검사를 직접 실행 | opus |

## 레이더 예약 실행

`scripts/radar.sh`는 헤드리스 Claude Code 세션에서 `/idea-radar`를 실행합니다. 예를 들어 cron으로 매주 실행할 수 있습니다. 요약을 `ideas/radar/<date>.md`에 쓰고, 지출 한도(`RADAR_MAX_USD`, 기본값은 실행당 15 USD)에 도달하면 멈춥니다. `RADAR_MODEL`은 레이더 세션의 모델을 설정하며(기본값 `sonnet`), 워크플로 에이전트는 각자의 모델을 그대로 사용합니다. 창업자 프로필이 필요하고, 방향은 `profile/directions.md`나 인수에서 가져옵니다. 설정 방법은 스크립트 맨 위에 있습니다.

## 구조

```
.claude/agents/      일곱 개의 에이전트
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (라우터, 단계, ledger.py), idea-radar, continue-project
scripts/radar.sh     무인 레이더
CLAUDE.md            파이프라인 규칙
profile/ ideas/ mvps/   사용자 데이터, 첫 실행 때 생성 (모두 git에서 제외)
```

`profile/`, `ideas/`, `mvps/`는 이 저장소에 커밋되지 않으므로 git이 백업해 주지 않습니다. 중요한 데이터라면 별도로 백업해 두세요.

## 사용자 지정

- **새 리서치 관점** — `.claude/workflows/idea-discovery.js` 맨 위의 관점 목록에 항목 하나를 추가합니다.
- **평가 기준표 가중치** — 같은 파일 맨 위의 상수입니다.
- **에이전트의 모델과 effort** — `.claude/agents/<name>.md`의 frontmatter입니다.

## 한계

- **점수는 수요의 증거가 아닙니다.** 점수는 찾은 근거에 따라 아이디어의 순위를 매길 뿐입니다. 수요를 보여 주는 것은 실제 고객을 대상으로 한 사용자의 실험뿐입니다.
- **"확인됨"은 의미를 기준으로 한 대조입니다.** `critic`은 페이지를 다시 열어 주장과 비교하지만, WebFetch는 페이지 원문 그대로가 아니라 풀어 쓴 내용을 반환합니다. 결정하기 전에 핵심 출처를 직접 열어 보세요.
- **기간은 추정치입니다**. 실행 시간도, 아이디어 카드와 명세에 적힌 주 수와 일수도 마찬가지입니다.
- **웹 검색은 세션당 약 200회**이며 모든 에이전트가 함께 씁니다. `deep` 실행 한 번에 최대 140회를 쓸 수 있으므로, 다음 대규모 실행은 새 세션에서 시작하세요.
- **에이전트는 아무것도 게시하거나 전송하거나 배포하지 않습니다.** 메시지 전송, 랜딩 페이지 게시, 코드 푸시, 배포는 사용자가 합니다. 구축 단계는 사용자가 선택한 경우에만, 그것도 로컬에만 커밋됩니다.

## 권한

`.claude/settings.json`은 다음 작업을 확인 없이 허용합니다.

- 웹 검색과 페이지 가져오기(`WebSearch`, `WebFetch`)
- `profile/`, `ideas/`, `mvps/`의 파일 편집
- 네 개의 워크플로 시작
- `ledger.py` 실행

따라서 워크플로가 비용을 쓰기 전에 Claude Code 자체가 멈춰 세우지는 않습니다. `/idea-to-mvp`는 유료 실행 전마다 추정치를 보여 주고 동의를 구하지만, `/idea-radar`는 묻지 않습니다. 프로젝트를 사용하기 전에 이 파일을 검토하세요.

## 비용

워크플로는 많은 서브에이전트와 웹 검색을 시작하므로, 한 번 실행할 때마다 Claude 요금제 한도나 API 예산이 눈에 띄게 소모됩니다. `quick` 등급부터 시작하세요.

## 라이선스

[MIT](LICENSE)
