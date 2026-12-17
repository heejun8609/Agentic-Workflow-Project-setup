# Codex Project Setup Guide

> `CODEX_PROJECT_SETUP_PROMPT.md` 사용 설명서 (Codex판, 저장소의 `codex/` 폴더). 동작은 Codex CLI 0.177.1(2026-12)에서 확인했고, 작은 Python 프로젝트에 셋업을 세 번 실행해 결과를 반영했습니다. 마지막 실행 결과는 [`examples/textstats/`](examples/textstats/)에 있습니다.
>
> Claude Code판은 [`claude-code/`](../claude-code/), Kiro판은 [`kiro/`](../kiro/)에 있습니다. 작업 관리 방식·품질 기준·안전장치는 세 판이 같고, 파일 위치와 형식만 다릅니다.

---

## 처음 쓰는 경우

1. **프로젝트 열기**: 셋업할 프로젝트의 **루트 폴더**에서 Codex를 엽니다. Git 작업 트리가 아니면 반드시 루트에서 여세요 ([문제 해결](#9-문제-해결)). 추론 강도는 `high` 이상으로 둡니다(`/model`에서 선택하거나 `codex -c model_reasoning_effort=high`로 시작). 기본값이 `low`인 모델에서는 스킬이 절차 없이 짧게 만들어집니다
2. **요청 보내기**: [시작하기](#4-시작하기)의 요청문을 보냅니다. 빈 폴더라면 프로젝트 목표를 한 문장 덧붙입니다
3. **추천·쓰기 승인**: Codex가 프로젝트 유형과 추천 스킬·역할 목록을 보여 주면 검토하고 승인합니다. `.agents/`·`.codex/` 폴더에 쓰는 명령도 승인을 요청합니다(샌드박스 보호 경로)
4. **결과 확인**: 최종 보고에서 만든 파일, 미실행 항목, 사용자 결정이 필요한 항목을 확인합니다
5. **새 세션**: 루트에서 새 세션을 열고 `/skills`로 스킬 목록을 본 뒤 `$status`로 첫 작업을 시작합니다

> `$auto-work`는 Codex가 파일을 직접 고칩니다. 처음에는 `$auto-work --max-tasks 1 --interactive`로 한 건씩 확인하며 실행하세요.

---

## 목차

1. [개요](#1-개요)
2. [사전 준비](#2-사전-준비)
3. [셋업 방식 선택](#3-셋업-방식-선택)
4. [시작하기](#4-시작하기)
5. [셋업 후 확인](#5-셋업-후-확인)
6. [일상 워크플로우](#6-일상-워크플로우)
7. [생성되는 파일 구조](#7-생성되는-파일-구조)
8. [Claude Code판과 다른 점](#8-claude-code판과-다른-점)
9. [문제 해결](#9-문제-해결)
10. [사용 시 주의사항](#10-사용-시-주의사항)

---

## 1. 개요

`CODEX_PROJECT_SETUP_PROMPT.md`는 Codex가 직접 읽고 실행하는 셋업 지침입니다. 다른 판처럼 프롬프트를 단계마다 붙여 넣지 않고, 파일을 한 번 읽게 하면 Codex가 Phase 0~8을 차례로 실행합니다.

- 프로젝트를 분석해 **AGENTS.md**(작업 지침)를 만듭니다
- **PLAN.md / PROGRESS.md / BACKLOG.md**로 작업 관리 체계를 만듭니다. 막힌 작업은 BACKLOG로 나누고, 완료 항목은 PROGRESS로 옮깁니다
- **USER_TASKS.md**로 사용자만 할 수 있는 일(발송·승인·로그인·회의·판정)을 AI 작업과 나눠 관리하고, 필요하면 **REQUESTS.md**로 다른 사람에게 받을 자료·회신을 관리합니다. 에이전트는 사람 일을 대신하지 않고 행으로 남깁니다
- 지난달 PROGRESS 기록은 `.agents/progress/YYYY-MM.md`로 나눠 보관합니다
- 프로젝트 유형(코드 개발형 / 분석·문서형 / 혼합)을 판단해 **스킬**(`.agents/skills/`)과 **역할**(`.codex/agents/`)을 만듭니다
- 검증·유지보수 스킬과 **자율 작업 루프**(`$auto-work`)를 만들고, 셋업 검증 한 건으로 확인합니다

---

## 2. 사전 준비

- [x] Codex(CLI, IDE 확장, 앱 중 하나)가 설치되어 있고 로그인되어 있음
- [x] 셋업할 프로젝트 폴더가 있음
- [x] (권장) Git 작업 트리임. 아니면 루트에서 시작해야 합니다
- [x] (권장) 테스트·빌드 명령이 있음. 분석·문서형이면 없어도 됩니다
- [x] 기존 업무 문서(작업 리스트, WBS, 회의록)가 있으면 경로를 알아 둡니다. 요청에 함께 적으면 Codex가 먼저 읽습니다

### 이 가이드 받기

링크를 주면 Codex가 직접 읽습니다. 내려받아 쓰려면 셋업할 프로젝트 폴더 **밖**에 받습니다. 프로젝트 안에 두면 Codex가 가이드까지 프로젝트 파일로 분석합니다.

```bash
git clone https://github.com/heejun8609/Agentic-Workflow-Project-setup.git ~/agentic-setup-guide
# Codex판은 ~/agentic-setup-guide/codex/ 에 있다
```

---

## 3. 셋업 방식 선택

| 방식 | 요청 예 | 동작 | 맞는 경우 |
|------|--------|------|----------|
| **한 번에** (기본) | "이 지침을 현재 프로젝트에 적용해줘" | Phase 0~8과 셋업 확인. Phase 4 추천은 승인 후 진행 | 대부분 |
| **단계별** | "Phase 1~3만 적용해줘" → "Phase 4 진행해줘" | 지정한 Phase만 실행하고 결과를 보고 | 단계마다 결과를 확인하고 싶을 때 |
| **최소** | "최소 셋업만 해줘" | AGENTS.md, 계획 문서(PLAN·PROGRESS·BACKLOG·USER_TASKS), 스킬 `status`·`auto-work`·`verify-implementation` | 빈 폴더, 작은 프로젝트 |

- 셋업은 대화형(CLI·IDE·앱 세션)으로 실행하세요. 비대화 실행(`codex exec`)은 승인을 받을 수 없어 공통 기본 스킬과 유형별 기본 세트만 만들고, 나머지는 "사용자 결정 필요"로 남깁니다. `.agents/`·`.codex/`에도 쓸 수 없어 셋업 파일 전부가 `codex-setup.patch` 하나로 남으니, 내용을 확인한 뒤 `git apply codex-setup.patch`로 적용하세요
- 프로젝트 성격에 맞는 지시를 요청에 덧붙일 수 있습니다

```text
# 테스트 중심 프로젝트라면
테스트 커버리지 측정 스킬도 추천해줘.

# 코드를 고치지 않는 분석 작업이라면
분석·문서형으로 셋업해줘. 분석 대상 폴더는 <경로>이고 수정하지 않는다.

# 다른 사람에게 자료·회신을 받아야 하는 프로젝트라면
REQUESTS.md와 track-request, draft-message도 만들어줘. 메시지 초안 폴더는 <경로>야.

# 다른 AI 도구 설정이 이미 있다면
.kiro/steering/을 규칙 원본으로 두고 AGENTS.md는 그 원본을 읽게 연결해줘.
```

---

## 4. 시작하기

프로젝트 루트에서 Codex를 열고 아래 요청을 보내세요.

```text
https://github.com/heejun8609/Agentic-Workflow-Project-setup/tree/main/codex
이 폴더의 CODEX_PROJECT_SETUP_PROMPT.md를 읽고 현재 열린 프로젝트에 적용해줘. 기존 규칙과 진행 기록을 보존하고, 셋업 검증 한 건까지 실행한 뒤 결과를 알려줘.
```

링크를 열지 못하면 원문 주소(`https://raw.githubusercontent.com/heejun8609/Agentic-Workflow-Project-setup/main/codex/CODEX_PROJECT_SETUP_PROMPT.md`)를 대신 주세요. 네트워크가 막힌 환경에서는 [실행 프롬프트](./CODEX_PROJECT_SETUP_PROMPT.md)를 내려받아 세션에 첨부하거나 로컬 경로를 알려 주고 같은 요청을 보내세요.

---

## 5. 셋업 후 확인

셋업을 마치면 프로젝트 루트에서 **새 세션**을 열고 `/skills`로 스킬 목록을 확인하세요. 셋업한 세션에는 새 스킬이 목록에 없을 수 있습니다.

| 확인 | 방법 | 기대 결과 |
|------|------|----------|
| 지침이 읽히는지 | `codex debug prompt-input` (모델 호출 없음) | 출력에 AGENTS.md 본문과 스킬 이름이 있음 |
| 현황 | `$status` | 실제 계획에 있는 담당자, 차단 사유, 다음 작업 |
| 작업 한 건 | `$auto-work --max-tasks 1 --interactive` | 담당 표시, 작업 결과, 완료 기준 검증, 진행 기록 |
| 검증 | `$verify-implementation` | 항목별 검증 근거와 미실행 사유 |

`/status`는 Codex 내장 명령이라 세션 설정과 토큰 사용량을 보여 줍니다. 셋업으로 만든 현황 스킬은 `$status`로 부르세요.

---

## 6. 일상 워크플로우

### 세션 시작 시

AGENTS.md의 세션 규칙에 따라 Codex가 PLAN·BACKLOG·PROGRESS를 읽고 상태를 보고합니다. USER_TASKS.md의 7일 안 기한(내가 할 일)도 함께 알려 줍니다. 직접 확인하려면 `$status`를 부르세요. BACKLOG의 Unblock trigger가 풀린 항목이나 지난달 PROGRESS 기록이 있으면 Codex가 승격·보관 여부를 묻습니다.

### 자주 쓰는 요청

| 요청 | 하는 일 |
|------|--------|
| `$status` | 현황, 마감, 차단 사유 |
| `$auto-work --max-tasks 3` | PLAN의 우선순위 높은 작업부터 처리. `[사용자]` 번호가 있는 일은 건너뜀 |
| `$user-tasks` | 내가 할 일을 기한순으로. 끝나면 "H-03 완료: …"라고 알림 |
| `$track-request M1 발송 12/18` | (REQUESTS.md를 쓰면) 보냈다·회신 왔다를 관련 문서에 한 번에 반영 |
| `$draft-message {받는 사람} {목적}` | (선택) 요청·공유 메시지 초안. 발송은 직접 |
| `$clarify-requirements` | 완료 기준이 모호한 작업을 질문으로 정렬 |
| `$verify-implementation` | 등록된 `verify-*` 전부 실행 |
| `$diagnose-bug {증상}` | 근본원인 추적 |
| `$manage-skills` | 바뀐 코드에 맞춰 스킬·역할 점검 |
| `$archive-progress --dry-run` | 보관할 PROGRESS 기록 미리 보기 |
| "`cleanup-auditor` 역할로 감사해줘" | 읽기 전용 세션으로 정리 후보 보고 |

### 세션 종료 시

"세션 마무리해줘"라고 요청하면 Codex가 PROGRESS의 Active 표를 정리하고 세션 요약(수행 작업, 변경 파일, 사용한 스킬과 결과, 다음 권장 작업)을 씁니다.

### 코드가 바뀐 뒤

새 기능을 넣었거나 PR을 만들기 전에는 `$manage-skills`로 스킬이 바뀐 코드를 따라가는지 점검하세요. 스킬 수정은 한 번에 스킬당 3곳까지, 개선·회귀 사례를 확인한 뒤에만 반영됩니다.

### 월이 바뀌었을 때

`$archive-progress`로 지난달 기록을 `.agents/progress/YYYY-MM.md`로 옮깁니다. 이동 대상을 먼저 보여 주고 승인 후 옮깁니다.

### 작업별 모델 분담 (선택, Phase 9)

검증을 다른 모델에 맡기려면 셋업 때 "Phase 9도 만들어줘"라고 요청합니다. 만든 뒤에는 `$plan-implement-verify {작업 설명}`으로 실행합니다. 검증 단계는 `codex exec -m {모델} --sandbox read-only`로 돌아가므로, 세션 안에서 실행 승인 요청이 뜰 수 있습니다. 모델 ID는 `codex debug models`로 확인하세요.

---

## 7. 생성되는 파일 구조

```
your-project/
├── AGENTS.md                     # 작업 지침 (32 KiB 이내, 매 세션 자동으로 읽힘)
├── PLAN.md                       # 지금 할 수 있는 작업
├── PROGRESS.md                   # 이번 달에 한 일
├── BACKLOG.md                    # 막힌 작업과 해소 조건
├── USER_TASKS.md                 # 사용자만 할 수 있는 일 (H-NN, PLAN `[사용자]` 줄이 번호로 가리킴)
├── REQUESTS.md                   # (선택) 다른 사람에게 받을 자료·회신 관리표
├── .agents/
│   ├── skills/                   # 스킬 ($이름으로 호출)
│   │   ├── status/ auto-work/ verify-implementation/ manage-skills/ archive-progress/
│   │   ├── user-tasks/ (track-request/ draft-message/)       # 사람 일 관리 세트 (모든 유형)
│   │   ├── clarify-requirements/ tdd/ diagnose-bug/          # 엔지니어링 세트 (코드 개발형)
│   │   └── cleanup-deadcode/ cleanup-files/ refactor-safe/   # 정리 세트 (코드 개발형)
│   ├── references/               # project-conventions, skill-cross-reference, safe-cleanup-strategy, CONTEXT
│   └── progress/                 # 지난달 PROGRESS 보관 (YYYY-MM.md)
└── .codex/
    ├── agents/cleanup-auditor.toml   # 역할
    └── workflow-output/              # (선택) Phase 9 작업 중 사본
```

실제 결과는 [`examples/textstats/`](examples/textstats/)를 보세요. 이 예시는 사람 일 관리 세트(USER_TASKS.md, `user-tasks`)를 넣기 전에 만들었습니다. 이 세트의 템플릿은 [`templates/`](templates/)에 있습니다. 작은 Python CLI에 비대화 실행(추론 강도 `high`)으로 셋업하고 패치를 적용한 상태를 고치지 않고 그대로 둔 것입니다. 그래서 BACKLOG의 패치 적용 대기 항목도 실행 당시 그대로 남아 있습니다.

분석·문서형이면 정리 세트와 `tdd` 대신 분석 섹션 작성, 문서 검증, 기준선 검사(`.agents/baseline/`), 읽기 전용 검토 역할, 메시지 초안 스킬이 들어갑니다.

---

## 8. Claude Code판과 다른 점

| Claude Code판 | Codex판 | 비고 |
| --- | --- | --- |
| 프롬프트를 Phase마다 붙여 넣음 | Codex가 지침 파일을 읽고 실행 | 단계별 실행도 요청으로 가능 |
| CLAUDE.md, `@파일` import | AGENTS.md | Codex는 import와 링크를 펼치지 않습니다. 꼭 읽을 파일은 지시문으로 적습니다. 프로젝트 지침 합계 32 KiB를 넘으면 잘립니다 |
| `.claude/skills/<이름>/SKILL.md` | `.agents/skills/<이름>/SKILL.md` | frontmatter 허용 키는 `name`, `description`, `license`, `allowed-tools`, `metadata`입니다 |
| description에 트리거 문구를 적극적으로 | description은 간결하게, 요청 표현은 AGENTS.md 표에 | 시작 목록에 스킬 이름만 보일 수 있습니다 |
| `/스킬 이름` | `$스킬 이름`, `/skills` | `/status`는 Codex 내장 명령입니다 |
| `.claude/agents/*.md` (자동 위임) | `.codex/agents/*.toml` + 하위 에이전트 또는 `codex exec` | 하위 에이전트는 명시적으로 요청할 때만 만들어지고 같은 폴더에 쓸 수 있습니다. 쓰기를 막으려면 읽기 전용 별도 세션을 씁니다 |
| `.claude/references/`, `.claude/progress/` | `.agents/references/`, `.agents/progress/` | 레퍼런스는 자동으로 읽히지 않습니다 |
| (Kiro판) 워크플로우 레시피 | 오케스트레이터 스킬 + `codex exec` | Phase 9 |

---

## 9. 문제 해결

| 증상 | 확인할 것 |
| --- | --- |
| `/skills`에 스킬이 없다 | 프로젝트 루트에서 새 세션을 열었는지, 스킬이 `.agents/skills/<이름>/SKILL.md`에 있는지, 폴더 이름과 `name`이 같은지 확인하세요 |
| AGENTS.md 규칙을 따르지 않는다 | 하위 폴더에서 시작했는지, Git 작업 트리가 아닌지, 지침이 32 KiB를 넘는지 확인하세요. `codex debug prompt-input`으로 실제로 읽힌 지침과 스킬 목록을 볼 수 있습니다(모델 호출 없음) |
| 기존 CLAUDE.md·`.kiro/` 규칙을 따르지 않는다 | Codex는 이 파일들을 읽지 않습니다. AGENTS.md에 원본을 읽으라는 지시가 있는지 확인하세요 |
| 스킬이 자동으로 쓰이지 않는다 | `$이름`으로 직접 부르세요. 자주 쓰는 요청 표현을 AGENTS.md "요청별 스킬·역할" 표에 더하세요 |
| 역할에 위임하지 않는다 | 하위 에이전트는 명시적 요청이 있어야 만들어집니다. "`<역할>` 역할로 맡겨줘"라고 요청하거나 AGENTS.md에 위임 조건을 적으세요 |
| `.codex/agents/`의 역할이 적용되지 않는다 | 역할 파일에 `name`, `description`, `developer_instructions`가 모두 있는지 확인하세요. 프로젝트 `.codex/config.toml`은 신뢰한 프로젝트에서만 적용되므로 신뢰 설정도 확인하세요 |
| `codex exec`가 실행되지 않는다 | Git 작업 트리가 아니면 `--skip-git-repo-check`를 붙이세요. 세션 안에서 부를 때는 네트워크 승인이 필요할 수 있습니다 |
| 모델 ID가 없다고 나온다 | `codex debug models`로 실제 ID를 확인하세요. 제공자 설정에 따라 접두사가 붙습니다 |
| `.agents`·`.codex`를 만들 수 없다 (`Operation not permitted`) | 샌드박스 보호 경로입니다. 대화형 세션에서 쓰기 승인을 하세요. 비대화 실행이었다면 Codex가 남긴 `codex-setup.patch`를 확인하고 적용하세요 |
| 스킬이 모두 짧고 단계 설명·PASS/FAIL이 없다 | 추론 강도가 `low`였거나 여러 스킬을 한꺼번에 찍어낸 경우입니다. 추론 강도를 `high` 이상으로 올리고 "스킬마다 템플릿 절을 모두 채워 하나씩 다시 써줘"라고 요청한 뒤, 실행 프롬프트 셋업 확인 1단계의 구조 점검으로 확인하세요 |
| 스킬이 너무 많이 생겼다 | `$manage-skills`로 겹치는 스킬을 찾아 합치거나, 쓰지 않는 스킬 폴더를 지우세요 |
| auto-work가 같은 작업을 반복한다 | `--max-tasks`를 줄이고 `--interactive`를 쓰세요. 실패한 항목은 `[!]`로 표시돼야 합니다. 완료 기준이 모호하면 `$clarify-requirements`로 먼저 정하세요 |

---

## 10. 사용 시 주의사항

- **토큰·비용**: 셋업은 프로젝트를 넓게 읽어 토큰을 많이 씁니다. 추론 강도 `high`는 `low`보다 몇 배 더 씁니다(작은 프로젝트 시험에서 입력 약 5배, 출력 약 3.5배, 입력 대부분은 캐시). Phase 9 검증은 모델을 한 번 더 호출합니다
- **셋업 전 백업**: Git이면 셋업 전에 작업을 커밋하거나 stash해 두세요. Git이 아니면 폴더를 복사해 두세요
- **AI 생성물 검토**: 만들어진 AGENTS.md와 스킬은 꼭 읽어 보세요. 잘못된 명령·경로가 들어가면 이후 모든 세션이 따라 합니다
- **auto-work 안전**: commit·push·배포·발송은 요청할 때만 합니다. 처음에는 한 건씩 실행하세요
- **Git 추적**: AGENTS.md·`.agents/`를 팀과 공유할지, 개인용으로 둘지 셋업 때 정합니다 (Phase 3). PLAN·PROGRESS·BACKLOG·USER_TASKS·REQUESTS는 개인 작업 기록이라 팀 공유 방식에서도 로컬 전용으로 둡니다. `.gitignore`에 넣어도 Codex는 그대로 읽습니다
- **다른 AI 도구와 함께 쓸 때**: 규칙 원본은 한 곳에 두고 AGENTS.md는 연결만 합니다. 같은 파일을 여러 도구가 동시에 고치지 않게 PLAN의 `[~] (담당)` 표시를 지키세요
- **이 가이드 파일**: 대상 프로젝트에 복사하지 않습니다. 셋업할 때만 읽게 합니다. [`templates/`](templates/)의 템플릿 파일만 복사해 씁니다

---

## 다른 도구판

이 폴더에는 Codex 셋업에 쓰는 파일만 둡니다. Claude Code판은 [`claude-code/`](../claude-code/), Kiro판은 [`kiro/`](../kiro/)에 있습니다. 도구 고르기는 [저장소 README](../README.md)를 보세요.
