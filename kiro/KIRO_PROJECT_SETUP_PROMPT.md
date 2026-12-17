# Kiro Project Setup Prompt

> **범용 프로젝트 설정 프롬프트** — 어떤 프로젝트에든 적용 가능한 Kiro AI 에이전트 환경 구축 가이드.
> 아래 프롬프트를 순서대로 Kiro 채팅에 입력하면, AI가 프로젝트를 분석하고 steering/스킬/에이전트/워크플로우를 자동 구축합니다.
> Claude Code 원본은 같은 저장소 `claude-code/` 폴더의 `CLAUDE_CODE_PROJECT_SETUP_PROMPT.md`에 있습니다.

---

## 사용법

1. Kiro IDE에서 프로젝트 폴더를 연다 (Kiro CLI는 프로젝트 폴더에서 `kiro-cli chat`). 저장소를 고치지 않는 분석 작업이면 저장소의 상위 폴더를 연다 (Phase 3 선택지)
2. 새 세션 화면("Let's build")에서 워크플로우 에이전트(Spec, Plan, Bug Fix, Quick Spec)를 고르지 말고, 기본(Default) 에이전트 채팅에 아래 **Phase 1 ~ Phase 8**을 순서대로 입력한다 (Phase 9는 작업별로 모델을 나누고 싶을 때만). Plan 에이전트는 읽기 전용이라 파일을 만들지 못한다
3. 각 Phase의 `{placeholder}`를 실제 프로젝트 내용으로 치환한다
4. AI 응답을 검토하고 승인/수정하며 진행한다

> **Tip**: Phase 1~3 은 한 번에 입력해도 무방. Phase 4~8 은 결과를 확인하며 단계별로 진행 권장.

### Claude Code → Kiro 대응표

| Claude Code 원본 | Kiro 버전 | 비고 |
|------------------|-----------|------|
| `CLAUDE.md` | `.kiro/steering/product.md`·`tech.md`·`structure.md`·`agent-rules.md` (`inclusion: always`) | 모든 대화에 자동 포함 |
| `.claude/skills/{name}/SKILL.md` | `.kiro/skills/{name}/SKILL.md` | 같은 Agent Skills 표준. frontmatter는 `name`·`description`만 사용 |
| `.claude/agents/{name}.md` | `.kiro/agents/{name}.md` | `tools` 형식이 다름 (`["read", "shell"]`) |
| `.claude/references/*.md` | `.kiro/steering/*.md` (`inclusion: manual`) | 채팅에서 `#파일명`으로 첨부 |
| `.claude/progress/` | `.kiro/progress/` | 경로만 변경 |
| Task tool 서브 에이전트 | Kiro 서브에이전트 | description 기반 자동 위임 |
| `$ARGUMENTS` | "입력 인자"로 풀어 쓰기 | Kiro IDE는 치환하지 않음 (CLI만 지원) |
| `/plugin marketplace add ...` | 해당 없음 | Claude Code 플러그인은 Kiro에서 쓸 수 없음 |

---

## Phase 1: 프로젝트 기반 설정 (steering)

```
이 프로젝트를 분석하여 Kiro steering 파일 4개를 `.kiro/steering/`에 생성해줘.

먼저 읽을 기존 업무 문서 (있으면): {기존 업무 문서 경로 — 작업 리스트, WBS, 회의록, 이전 분석·진행 결과. 없으면 이 줄을 지운다}
- 코드보다 이 문서들을 먼저 읽고 프로젝트 목표·용어·현재 업무를 파악해
- steering에는 문서 내용을 복사하지 말고 경로와 역할만 적어 (원본이 바뀌면 복사본과 어긋남)
- 날짜·담당자·작업 ID는 문서에 있는 값만 쓰고, 없는 값은 추측하지 마

모든 파일 맨 위에 아래 frontmatter를 넣어 항상 로드되게 해:
---
inclusion: always
---

1. **product.md**
   - Project Overview: {프로젝트 목표 한두 줄 설명}
   - Core Concepts: 프로젝트의 핵심 개념, 용어, 도메인 지식 정리
   - 현재 업무: 진행 중인 작업과 원본 문서 위치 (기존 업무 문서가 있을 때)
2. **tech.md**
   - Tech Stack: 핵심 기술 스택
   - Running Commands: 빌드, 테스트, 린트, 실행 등 주요 명령어 목록
   - 실행 환경 현황: 이 PC에서 실제로 실행할 수 있는지 (언어 버전, 설정 파일, 자격 증명 유무). 실행할 수 없으면 그렇게 적고, 명령어는 "미실행"으로 표시
3. **structure.md**
   - Folder Structure: 현재 디렉토리를 탐색하여 주요 폴더/파일 트리를 작성
4. **agent-rules.md**
   - AI Instructions: AI 에이전트가 반드시 지켜야 할 규칙들:
     - 생성 결과물(빌드 산출물, 생성된 파일)을 직접 수정하지 말고,
       이를 만드는 소스 코드/스크립트를 수정하여 재생성할 것
     - 코드 수정 전 대상 파일을 반드시 읽은 후 수정할 것
     - 코드 변경 후 반드시 테스트를 실행하여 전체 PASS 확인할 것
     - 명시적 요청 없이 git commit/push하지 말 것
     - 서브에이전트 병렬 실행 시 동시 최대 3개로 제한할 것
   - Custom Skills & Agents: (스킬/에이전트 생성 후 여기에 등록)
```

> **Tip**: product/tech/structure는 Kiro 패널 Steering 섹션의 **Generate Steering Docs** 버튼으로 먼저 만든 뒤, 위 프롬프트로 보완하고 `agent-rules.md`만 추가해도 된다.

### 선택적 강화: Graphify 지식 그래프 (대형·복잡 코드베이스 권장)

프로젝트가 크거나 구조 파악이 어려우면, steering 작성 **전에** 코드베이스를 지식 그래프로 1회 매핑하여 분석 근거로 삼는다.

    /graphify .

- 산출물: 대화형 HTML 그래프 + **God 노드(가장 많이 연결된 개념)/커뮤니티 리포트** + 질의용 JSON (`graphify-out/`)
- God 노드·커뮤니티를 `structure.md`(Folder Structure)·`product.md`(Core Concepts) 작성 근거로 사용 (grep 반복 대신 그래프로 구조를 한 번에 파악)
- 코드는 tree-sitter 로컬 파싱이라 API 비용 0 (문서·이미지 추출만 모델 토큰 소비)
- 미설치 시: `uv tool install graphifyy && graphify kiro install` (Kiro IDE/CLI용 설치). 슬래시 명령이 동작하지 않으면 터미널에서 `graphify .`를 직접 실행
- **선택 사항** — Graphify가 없어도 Phase 1은 grep/read 기반으로 정상 동작. 외부 CLI 의존이므로 필수 경로로 강제하지 않는다.

### 핵심 원칙
- `inclusion: always` steering은 AI 에이전트의 **진입점** — 모든 대화에 자동 포함됨
- 프로젝트 구조가 변경되면 `structure.md`도 반드시 동기화
- always steering이 길면 매 대화마다 토큰 낭비 → 핵심만 간결하게, 상세 내용은 `inclusion: manual` steering(Phase 6)이나 스킬 하위 `references/`로 분리
- 다른 AI 도구와 같은 규칙을 공유하려면 steering 대신 루트 `AGENTS.md`를 써도 된다 (Kiro가 항상 포함하지만 inclusion 모드는 지원하지 않음)
- 다른 AI 도구와 함께 쓰는 프로젝트는 규칙 원본을 한 곳에 둔다. 다른 도구의 규칙 파일이 이미 원본이면 그대로 두고, steering에는 원본을 읽으라는 지시와 Kiro에서만 다른 점만 적는다
- 기존 업무 문서가 있으면 steering은 그 문서를 가리키는 색인 역할만 한다. 두 곳에서 같은 내용을 관리하면 한쪽만 고쳐져 어긋난다
- 코드를 고치지 않는 분석·문서형 프로젝트면 `agent-rules.md`의 AI Instructions를 Phase 4 "프로젝트 유형 판단"에 맞게 바꾼다 (테스트 PASS 규칙 → 분석 대상 수정 금지, 확인 수준 표기)

---

## Phase 2: 진행 상황 및 계획 관리

```
다음 파일을 생성하고(PLAN·PROGRESS·BACKLOG·USER_TASKS, 다른 사람에게 자료·회신을 받는 프로젝트면 REQUESTS도), `.kiro/steering/agent-rules.md`에 세션 시작 시 이 파일들을 먼저 읽도록 지시를 추가해줘:

### PLAN.md
- 프로젝트를 분석하여 **지금 즉시 진행 가능한** 작업만 TODO 체크리스트로 작성
- Phase 1의 기존 업무 문서에 작업 리스트가 있으면 코드 분석 대신 그 리스트를 원본으로 삼는다: 작업 ID·완료 기준을 그대로 쓰고, PLAN 상단에 원본 경로를 적는다
- PLAN.md는 에이전트가 처리할 작업 큐다. 일정·담당의 원본은 업무 문서이며, 둘이 어긋나면 원본을 따르고 사용자에게 알린다
- **사람만 할 수 있는 일**(발송, 승인·결정, 로그인·자격 증명, 회의·자료 수령, 판정, 화면 확인)은 PLAN에 적지 않고 USER_TASKS.md에 `H-NN`으로 적는다. 에이전트는 할 수 있는 부분("초안 준비")까지만 PLAN에 둔다. 항목마다 첫 하위 줄에 `- [사용자] H-03, H-04`처럼 그 일을 기다리는지 번호로 적고, 없으면 `- [사용자] 없음`. 다른 사람의 회신·결정 대기는 BACKLOG로 보낸다
- 우선순위(P0/P1/P2)와 의존 관계를 명시
- 상태 표기: [ ] 대기, [~] 진행중(담당자 표기), [!] 블로커 — **완료 항목은 PLAN.md에 남기지 않고 즉시 제거**
- 완료 이력은 PROGRESS.md가 단일 출처(Single Source of Truth)이며, PLAN.md는 항상 미완료 작업만 보여줌
- 여러 세션·도구가 동시에 작업할 때 충돌을 방지하기 위한 잠금 규칙 포함 (`[~]` 항목은 가져가지 않음. 여러 도구가 함께 쓰면 담당에 도구 이름 표기, 예: `[~] (kiro)`)
- 상단에 BACKLOG.md 링크 + 완료 이력 안내(PROGRESS.md 참조) 명시

### PROGRESS.md
- "진행 중인 작업 (Active)" 테이블: 작업 ID, 내용, 담당 에이전트, 시작 시간
- "이번 달 세션 요약" 섹션: 날짜, 수행 작업, 변경 파일, 다음 권장 작업 — **당월 entries만 유지**
- 상단에 archive 안내: 이전 월 entries는 `.kiro/progress/YYYY-MM.md`로 이관됨
- 세션 종료 시 Active 테이블을 정리하고 세션 요약을 작성하는 절차
- 작업 완료 시 PLAN.md에서 해당 항목을 삭제하고 본 파일에 세션 기록 항목으로 추가

### .kiro/progress/ (월별 archive)
- 전월 이전 PROGRESS.md entries를 월 단위 파일로 분할 보관 — `YYYY-MM.md` 형식 (예: `2026-04.md`)
- 각 archive 파일 헤더: `# PROGRESS Archive YYYY-MM` + 해당 월의 세션 목록
- 세션 시작 시 PROGRESS.md를 점검하여 당월 이외 entries 발견 시 archive 후보로 보고 (자동 이동 금지 — 사용자 승인 후 이동)
- 수동 실행 스킬: `/archive-progress` (Phase 5 단계에서 생성)

### BACKLOG.md
- 외부 의존성, 승인 대기, 외부 자원 부족 등으로 **즉시 진행 불가능한** 작업을 분리 보관
- 항목 ID 체계: `[BL-NN]` (BL = Backlog, 두 자리 일련번호)
- 각 항목에 다음 메타 필수:
  - **Blocker**: 무엇이 막고 있는지 (예: "BMW IT 보안팀 API 액세스 승인 대기")
  - **Unblock trigger**: 어떤 조건이 충족되면 해소되는지 (예: "액세스 키 발급 완료")
  - **Owner**: 해소 책임자
  - **Linked PLAN section**: 해소 시 PLAN.md의 어느 섹션(P0/P1/P2)으로 이동할지
- 우선순위는 의존성 해소 후 책정하되, 추정 우선순위(`(예상: P1)`)를 함께 기재 가능

### USER_TASKS.md (사용자 할 일 — AI 작업과 분리)
- 템플릿: `templates/USER_TASKS.md` (이 가이드 폴더). 머리말에 `다음 번호: H-NN`, 유형 7가지(회의·자료, 발송, 승인·결정, 자격 증명, 외부 환경, 판정, 화면 확인), 규칙
- 표 열: ID | 할 일 | 유형 | 기한 | 연결 | 끝나면 AI가 할 일. 한 행에 할 일 하나, 기한은 날짜(M/D) 앞에, 날짜가 없으면 조건만
- 끝난 일은 행을 지우고 PROGRESS.md에 근거를 적는다(PLAN과 같은 방식). PLAN `[사용자]` 줄에서도 번호를 뺀다
- 셋업 시점에 사람 일이 없으면 머리말과 빈 표만 만든다

### REQUESTS.md (선택: 요청·회신 관리표)
- 다른 사람에게 자료·회신을 받아야 하는 프로젝트만 만든다. 템플릿: `templates/REQUESTS.md`
- 메시지 묶음(M1, M2)과 항목(질문·자료) 두 표, 상태 범례(초안·발송·보류·일부 회신·회신·해소), 묶음 상태 규칙, 해소 절
- 이 표는 요청 상태만, BACKLOG는 막힌 작업만, USER_TASKS는 사용자가 보낼 일만 맡는다. '초안' 묶음마다 USER_TASKS에 발송 행을 둔다

### agent-rules.md에 추가할 규칙:
- 세션 시작 시 PLAN.md, PROGRESS.md, BACKLOG.md를 먼저 읽고 현재 상태를 보고할 것
- 세션 시작 시 BACKLOG.md의 Unblock trigger를 점검하고, 해소된 항목이 있으면 사용자에게 PLAN.md 승격 여부를 물어볼 것
- 세션 시작 시 PROGRESS.md의 세션 날짜를 점검하여 당월 이외 entries가 있으면 archive 후보로 보고할 것 (자동 이동 금지 — 사용자 승인 후 `.kiro/progress/YYYY-MM.md`로 이동)
- 작업 시작 시 PLAN.md에서 해당 항목을 [~]로 변경하고 담당자를 기록할 것
- 작업 완료 시 **PROGRESS.md에 세션 기록을 추가하고, PLAN.md의 해당 항목 줄을 즉시 삭제할 것** — [x]로 남기지 말 것 (완료 이력 단일 출처는 PROGRESS.md)
- PLAN.md 작업 진행 중 외부 의존성으로 막히면 [!] 표시 후 BACKLOG.md로 이동하고, 이동 사실을 PROGRESS.md에 기록할 것
- BACKLOG.md 항목을 임의로 PLAN.md로 옮기지 말 것 — Unblock trigger 충족 증거가 필요함
- 다른 세션·도구가 [~]로 잡은 작업은 가져가지 말 것. 같은 작업 공간을 여러 도구가 함께 쓰면 담당 표시에 도구 이름을 넣을 것 (예: `[~] (kiro)`)
- 같은 파일을 동시에 수정하지 말 것
- 공유 문서(PLAN.md, PROGRESS.md, BACKLOG.md 등)는 저장 직전에 다시 읽고, 다른 세션의 변경이 보이면 덮어쓰지 말고 이어서 쓸 것
- 사람만 할 수 있는 일은 대신하지 말고 USER_TASKS.md에 `H-NN` 행으로 적고, 그 일을 기다리는 PLAN 항목의 `[사용자]` 줄에 번호를 적을 것
- 세션 시작 시 USER_TASKS.md의 7일 안 기한을 사용자에게 알릴 것. 사용자가 끝냈다고 알리면 `/user-tasks`로 행을 닫고 PROGRESS.md에 근거를 적을 것
- (REQUESTS.md를 쓰면) 메시지를 보내거나 회신을 받았다는 말을 들으면 `/track-request`로 REQUESTS·BACKLOG·USER_TASKS를 함께 고칠 것. 메시지는 초안만 쓰고 직접 보내지 말 것
- PLAN.md와 원본 업무 문서의 일정·담당이 어긋나면 원본을 따르고 사용자에게 알릴 것 (기존 업무 문서가 있을 때)
```

### 핵심 원칙
- **생성 결과물을 직접 수정하지 않는다** → 결과물을 만드는 소스/스크립트를 수정하고 재생성
- **PLAN.md = AI가 지금 할 수 있는 일, USER_TASKS.md = 사용자만 할 수 있는 일, BACKLOG.md = 의존성이 풀리면 할 일, PROGRESS.md = 무엇을 했는가 (당월), `.kiro/progress/` = 과거 월 archive**
- (선택) **REQUESTS.md = 다른 사람에게 받을 것** — 요청 상태는 여기, 막힌 작업은 BACKLOG, 보내는 일은 USER_TASKS에 두어 한 사실을 한 곳에만 적는다
- PLAN.md는 **미완료 작업만** 보여줌 — 완료 시 즉시 PROGRESS.md로 이관 후 PLAN.md에서 제거
- PROGRESS.md는 **당월 entries만** 유지 — 월이 바뀌면 `.kiro/progress/YYYY-MM.md`로 archive
- BACKLOG.md는 의존성이 해소되었을 때만 PLAN.md로 승격 — 차단 사유와 해소 조건을 항상 명시
- 병렬 작업을 위한 서브에이전트 활용, **동시 최대 3개**로 컨텍스트 폭발 방지
- (선택) PLAN.md가 짧게 유지된다면 `agent-rules.md`에 `#[[file:PLAN.md]]`를 넣어 매 대화에 최신 내용을 포함시킬 수 있다. 파일이 길어지면 매 대화 토큰이 늘어나므로 "세션 시작 시 읽기" 규칙만 두는 편이 낫다

---

## Phase 3: 핵심 파일 관리 정책

```
다음 파일들은 git에 커밋하지 않고 로컬에서만 관리한다.
.gitignore에 아래 패턴을 추가해줘:

PLAN.md
PROGRESS.md
BACKLOG.md
USER_TASKS.md
REQUESTS.md
.kiro/steering/
.kiro/skills/
.kiro/agents/
.kiro/progress/
graphify-out/

이 파일들은 AI 에이전트의 작업 환경이며, 프로젝트 코드와 분리하여 관리한다.
`.kiro/` 전체는 제외하지 않는다 — `.kiro/settings/`(MCP·권한 설정), `.kiro/specs/`, `.kiro/hooks/` 등
이 셋업과 무관한 Kiro 설정까지 함께 빠지기 때문이다.
(`graphify-out/`은 Graphify 지식 그래프 산출물 — 재생성 가능한 생성물이므로 커밋·정리 대상에서 제외한다.)
작업 후 필요에 따라 업데이트하되, 절대 자동 커밋하지 않는다.
```

> **참고**: 팀원과 AI 설정을 공유하려면 `.gitignore` 대신 별도 브랜치로 관리하거나,
> `.kiro/steering/`·`.kiro/skills/`·`.kiro/agents/`는 커밋하고 PLAN.md/PROGRESS.md/BACKLOG.md/USER_TASKS.md/REQUESTS.md/`.kiro/progress/`만 제외하는 전략도 가능.
> (Kiro 문서도 팀이 같은 워크플로우를 쓰도록 `.kiro/skills/`를 버전 관리하라고 권장한다.)

### 선택지: AI 작업 파일을 저장소 밖에 두기

저장소를 고치지 않는 작업(분석·감사)이거나, 저장소 사본이 Git 작업 폴더가 아닌 다운로드본이면 `.gitignore`를 바꾸지 않는 방법이 낫다.

```
your-workspace/            ← Kiro에서 여는 폴더 (워크스페이스 루트)
├── .kiro/                 ← steering, skills, agents, progress
├── PLAN.md  PROGRESS.md  BACKLOG.md  USER_TASKS.md  (REQUESTS.md)
└── your-repo/             ← 저장소 사본 (수정 없음)
```

- Kiro는 열린 폴더(워크스페이스 루트)의 `.kiro/`를 읽으므로, 저장소의 **상위 폴더**를 열면 작업 파일을 저장소 안에 둘 필요가 없다
- 저장소 안에 둬야 하면 `.gitignore` 대신 `.git/info/exclude`에 같은 패턴을 넣는다. 이 파일은 커밋되지 않아 공유 파일 변경이 생기지 않는다
- `structure.md`에는 워크스페이스 루트 기준 구조를 적고, 각 저장소 사본이 Git 작업 폴더인지 함께 적는다 (Git이 아니면 Phase 7의 기준선 검사를 쓴다)

---

## Phase 4: 스킬/에이전트 설계

### 먼저: 프로젝트 유형 판단

Part C(정리 세트)와 Part D(엔지니어링 세트)는 코드를 고치고 테스트로 검증하는 프로젝트를 전제로 한다. Part E(사람 일 관리 세트)는 유형과 관계없이 만든다.
기존 코드·자료를 읽고 문서를 만드는 일이 중심이면 기본 세트를 바꾼다.

| 유형 | 판단 기준 | 기본 세트 |
|------|----------|----------|
| 코드 개발형 | 코드를 고치고 테스트·빌드로 검증한다 | Part C 정리 세트 + Part D 엔지니어링 세트 그대로 |
| 분석·문서형 | 기존 코드·자료를 읽고 분석서, 대응표, 진단 보고서를 만든다. 분석 대상은 고치지 않는다 (예: 인수인계 코드 분석, 품질 진단, 감사) | 아래 "분석·문서형 대체 세트" |
| 혼합 | 단계에 따라 바뀐다 (예: 분석 → 리팩토링) | 지금 단계 기준으로 고르고, 단계가 바뀌면 `manage-skills`로 다시 고른다 |

**분석·문서형 대체 세트**

| 코드 개발형 기본 | 분석·문서형 | 이유 |
|-----------------|------------|------|
| `cleanup-deadcode`, `cleanup-files`, `refactor-safe` | 만들지 않음. `cleanup-auditor`만 읽기 전용판(개선 후보 보고)으로 | 분석 대상 수정 금지와 충돌 |
| `tdd` | 만들지 않음 | 구현 단계가 아님 |
| `diagnose-bug` | 정적판: 호출 경로·근거 행·재현 조건을 추적하고 수정 제안만 | 원인 진단은 필요하지만 수정은 담당자 몫 |
| (없음) | 분석 섹션 작성 스킬: 대상 파일을 읽고 입출력·설정 키·흐름·근거 행을 표로 | 주 산출물 |
| (없음) | 문서 검증 스킬 `verify-*`: 인용한 `파일 + 행`이 실제로 있고 주장과 맞는지, 확인 수준 표기, 비밀정보 | 분석서의 근거가 맞는지가 품질 기준 |
| (없음) | 기준선 검사 스킬 `verify-baseline-integrity` (Phase 7) | 분석 대상이 바뀌면 행 번호 근거가 무너짐 |
| (없음) | 읽기 전용 독립 검토 에이전트 | 작성자와 다른 컨텍스트에서 소스와 대조 |
| (없음) | 메시지 초안 스킬 (발송 안 함, Part E `draft-message`) | 분석 결과를 담당자 요청으로 넘김 |

분석·문서형이면 Phase 1의 `agent-rules.md` AI Instructions도 바꾼다:
- "코드 변경 후 테스트 PASS 확인" → "분석 대상 소스를 고치지 않는다. 실행하지 못한 확인은 PASS라고 쓰지 않고 '미실행'과 이유를 적는다"
- 확인 수준을 나눠 쓴다: 정적 확인(읽어서 확인) / 실행 확인 / 미측정 / 미확인 / (추정)
- 근거는 `파일 경로 + 행 번호`로 붙인다
- 비밀정보(설정 파일, 토큰) 값은 열거나 기록하지 않는다
- 담당자에게 보내는 메시지는 초안만 쓴다
- 비용·외부 호출이 생기는 실행은 사용자 승인 후에만 한다

```
먼저 이 프로젝트의 유형을 근거와 함께 판단해:
- 코드 개발형: 코드를 고치고 테스트·빌드로 검증한다 → 아래 8·9번 기본 세트를 그대로 포함
- 분석·문서형: 기존 코드·자료를 읽고 분석서·대응표·진단 보고서를 만들며, 분석 대상은 고치지 않는다
  → 정리 세트(cleanup-deadcode, cleanup-files, refactor-safe)와 tdd는 빼고, cleanup-auditor는 읽기 전용판, diagnose-bug는 수정 없는 정적판으로
  → 대신 분석 섹션 작성 스킬, 문서 근거 검증 스킬(verify-*: 인용한 파일·행이 실제로 있고 주장과 맞는지, 확인 수준 표기, 비밀정보),
    기준선 검사 스킬(verify-baseline-integrity), 읽기 전용 독립 검토 에이전트, 메시지 초안 스킬(발송 안 함)을 검토
- 혼합: 지금 단계 기준으로 고르고, 단계가 바뀌면 manage-skills로 다시 고른다

이 프로젝트를 분석하여 필요한 Skills와 Agents 아이디어를 추천해줘.

### 스킬 (Skills) — `.kiro/skills/`
반복적으로 수행하는 정형화된 작업. 메인 대화 안에서 지식/워크플로우를 주입한다.
다음 카테고리별로 분류하여 제안해줘:
1. **프로젝트 관리**: 상태 확인, 작업 계획, 세션 종료 처리, 사용자 할 일·요청 관리 (→ Phase 5의 "기본 포함 사람 일 관리 세트")
2. **파이프라인/빌드**: 빌드, 테스트, 배포, 데이터 생성 등 핵심 워크플로우
3. **품질 검증**: 린트, 테스트, 데이터 무결성, 보안 검사, 테스트 선행(TDD) 워크플로우
4. **분석 & 진단**: 코드 분석, 성능 프로파일링, 데이터 탐색, 버그 근본원인 진단 (grep 전에 `graphify query`/`explain`으로 구조 이해)
5. **코드 생성**: 보일러플레이트, 템플릿, 스캐폴딩
6. **문서 & 릴리스**: 문서 생성, 변경 이력, 버전 관리
7. **서버 & 배포**: 원격 서버 관리, 데이터 업로드
8. **정리 & 리팩토링**: 죽은 코드/파일 정리, 빈 폴더 제거, 동작 보존 리팩토링 (→ Phase 5의 "기본 포함 정리 세트"로 코드 개발형에 기본 생성)
9. **요구사항 정렬 & 엔지니어링 워크플로우**: 모호한 작업을 실행 전 질문으로 명확화, 테스트 선행, 버그 진단 (→ Phase 5의 "기본 포함 엔지니어링 워크플로우 세트"로 코드 개발형에 기본 생성)

### 에이전트 (Agents) — `.kiro/agents/`
자율적으로 판단하며 수행하는 독립 작업자. 별도 컨텍스트 윈도우에서 격리 실행된다.
스킬과 다른 점:
- description 매칭으로 Kiro가 서브에이전트로 자동 위임 (명시적 호출 없이도 발동)
- 별도 컨텍스트 윈도우에서 독립 실행 (메인 대화 오염 없음)
- 자체 모델(model), 도구(tools), 권한(permissions), 리소스(resources) 설정 가능
- 여러 서브에이전트를 병렬로, 또는 의존 순서(DAG)대로 실행 가능
적합한 작업: 장기 실행, 자동 감사, 패턴 탐지, 회귀 감지 등

각 제안에 대해:
- 이름 (kebab-case)
- 한 줄 설명
- 어떤 상황에서 사용하는지
- 예상 워크플로우 (3~5단계)
```

### 핵심 원칙
- **스킬** = 메인 대화에 주입되는 지식/워크플로우 (`.kiro/skills/`)
- **에이전트** = 별도 컨텍스트에서 자율 실행되는 독립 워커 (`.kiro/agents/`)
- 너무 많이 만들지 말고, 실제로 자주 쓸 것만 선별

### 선택적 강화: 에이전트 팀 아키텍처 (revfactory/harness 패턴)

에이전트가 **2개 이상이고 서로 협업**(중간 산출물 상호 참조, 피드백 교환)해야 한다면, 개별 에이전트를 나열하기 전에 팀 아키텍처 패턴을 먼저 선택한다:

| 패턴 | 적합한 상황 |
|------|------------|
| 파이프라인 | 순차 의존 작업 (A의 출력 → B의 입력) |
| 팬아웃/팬인 | 병렬 독립 작업 후 결과 통합 |
| 전문가 풀 | 상황에 따라 선택 호출 |
| 생성-검증 | 생성 후 별도 에이전트가 품질 검수 |
| 감독자 | 중앙 에이전트가 상태 관리·동적 분배 |
| 계층적 위임 | 상위 → 하위 재귀적 위임 |

- 협업 팀 구성 시 에이전트 간 **데이터 전달 방식**(파일 기반 `_workspace/{phase}_{agent}_{artifact}.md` / 반환값 기반)과 **에러 핸들링**(1회 재시도 후 재실패 시 누락을 명시하고 진행)을 오케스트레이터 스킬에 명시한다
- Kiro 서브에이전트는 의존 관계 그래프(DAG)와 루프를 지원한다. 예: "구현 후 리뷰어가 검토하고, 통과할 때까지 수정으로 되돌려줘"라고 요청하면 리뷰 출력에 트리거 문구(예: `NEEDS_CHANGES`)가 있을 때 구현 단계를 다시 실행하는 파이프라인을 만든다 (최대 반복 1~10회, 자기 자신이나 A→B→A 상호 루프는 불가). 생성-검증·파이프라인 패턴은 이 기능으로 구성한다
- **선택 사항** — 단일 에이전트·단발 작업이면 에이전트 직접 호출로 충분. [revfactory/harness](https://github.com/revfactory/harness)는 Claude Code 플러그인(`/plugin marketplace add`)이라 Kiro에 설치되지 않으므로, 팀 설계 패턴만 참고한다.

---

## Phase 5: 스킬 및 에이전트 생성 (품질 기준 준수)

```
이전 단계에서 승인된 스킬과 에이전트를 생성해줘.

**생성 전 중복 검토 (필수)**: `.kiro/skills/`·`.kiro/agents/`의 기존 항목과 역할이 겹치는지 먼저 확인하고,
겹치면 신규 생성 대신 기존 항목 확장(UPDATE)을 제안해 — 셋업을 반복하면 유사 스킬이 다른 이름으로 누적되기 쉽다.

**스킬·에이전트는 하나씩 작성 (필수)**: 이 지침의 절을 잘라 붙이거나 반복문 스크립트로 여러 파일을 한꺼번에 찍어내지 마.
그렇게 만들면 템플릿 섹션(워크플로우, 결과 출력)이 빠지고 스킬마다 같은 문장이 반복된다.
각 파일은 아래 템플릿의 섹션을 모두 채우고, 이 프로젝트에서 확인한 명령·경로·판단 기준을 넣어.

---

## Part A: 스킬 생성 (`.kiro/skills/`)

### 디렉토리 구조
`.kiro/skills/{skill-name}/SKILL.md`

### YAML Frontmatter (필수 필드)
---
name: {skill-name}                    # 디렉토리명과 일치 (소문자·숫자·하이픈, 최대 64자)
description: {한 줄 설명}. {트리거 조건}.   # 최대 1024자
---

- Kiro 스킬 frontmatter는 `name`·`description`이 필수이고, 선택 필드는 `license`·`compatibility`·`metadata`뿐이다
- Claude Code 전용 필드(`argument-hint`, `allowed-tools`)는 쓰지 않는다. 같은 정보는 본문 제목 바로 아래 인용 블록에 적는다:
  > **입력 인자**: `/{skill-name}` 뒤에 `{인자 형식}` 형식으로 입력 (생략 시 기본값)
  > **도구 범위**: {읽기 전용 / 파일을 직접 편집하지 않음 — 편집이 필요한 스킬은 이 줄 생략}
- 도구를 실제로 제한해야 하는 작업은 스킬이 아니라 에이전트(Part B)의 `tools`·`permissions`로 강제한다

### description 작성 가이드 — 적극적(pushy) 트리거 유도

description은 스킬의 유일한 자동 트리거 메커니즘이다 (시작 시 name·description만 로드되고, 요청과 맞을 때 본문이 로드됨).
에이전트는 트리거를 보수적으로 판단하는 경향이 있으므로,
**스킬이 하는 일 + 구체적 트리거 상황**을 모두 담아 적극적으로 작성한다:

- 나쁜 예: `"PDF 문서를 처리하는 스킬"`
- 좋은 예: `"PDF 읽기·텍스트/테이블 추출·병합·분할 등 모든 PDF 작업을 수행. .pdf 파일을 언급하거나 PDF 산출물을 요청하면 반드시 이 스킬을 사용할 것."`
- **후속 작업 키워드 포함**: "다시 실행", "재실행", "업데이트", "수정", "보완" — 초기 생성 키워드만으로는 후속 요청이 트리거되지 않는다
- 키워드가 유사하지만 이 스킬이 아닌 경우(near-miss)와 구분되도록 경계를 명시한다

### 필수 섹션 (이 순서를 지킬 것)

1. **# 제목** — 스킬의 한국어 제목

2. **도입부** — 입력 인자/도구 범위 인용 블록 + 1~2문장으로 입력 인자(슬래시 명령 뒤 텍스트)를 어떻게 처리하는지 설명
   - 본문에 `$ARGUMENTS`를 쓰지 않는다. Kiro IDE는 이를 치환하지 않고 슬래시 명령 뒤 텍스트를 추가 컨텍스트로 전달한다 (치환은 CLI 전용)

3. **## 실행 시점** — 이 스킬을 실행해야 하는 상황 (3~5개 bullet)
   - 구체적인 트리거 조건 명시
   - "~할 때", "~한 후", "~하기 전" 형태

4. **## 참조** — 관련 파일을 테이블 형식으로 나열
   | File | Purpose |
   |------|---------|
   | `실제/파일/경로` | 이 파일의 역할 |
   - 반드시 `ls`로 검증된 실제 경로만 사용 (플레이스홀더 금지)
   - 프로젝트 소스 파일 + 레퍼런스 문서 모두 포함

5. **## 워크플로우** (또는 ## 실행, ## 단계, ## 체크리스트)
   - `### Step N: 단계명` 형식으로 순서대로 기술
   - 검증 스킬의 경우 각 단계에 **PASS/FAIL 기준** 포함:
     - PASS: {통과 조건}
     - FAIL: {실패 조건과 대응 방법}
   - 사용할 도구와 명령어를 명시

6. **## 결과 출력** (또는 ## 보고) — 출력 형식 (마크다운 테이블 등)

7. **## 예외사항** — "다음은 **문제가 아닙니다**:" 형식으로 2~3개
   - False positive 방지를 위한 면제 케이스
   - 프로젝트 도메인에 맞는 현실적인 예외

### 크기 관리 — Progressive Disclosure (단계적 정보 공개)

컨텍스트 윈도우는 공공재다. 스킬은 3단계 로딩으로 컨텍스트를 관리한다:

| 단계 | 로딩 시점 | 크기 목표 |
|------|----------|----------|
| Metadata (name + description) | 항상 컨텍스트에 존재 | ~100단어 |
| SKILL.md 본문 | 스킬 트리거 시 | **500줄 이내** |
| 스킬 하위 `references/` · `scripts/` | 필요할 때만 | 제한 없음 (스크립트는 로딩 없이 실행 가능) |

- SKILL.md가 500줄에 근접하면 세부 내용을 스킬 하위 `references/`로 분리하고, 본문에는 "언제 이 파일을 읽으라"는 포인터만 남긴다
- 300줄 이상의 레퍼런스 파일에는 상단에 목차(ToC)를 포함한다
- 여러 실행에서 반복 작성되는 헬퍼 코드가 발견되면 `scripts/`에 미리 번들링한다

### 스킬 템플릿

---
name: {skill-name}
description: {한 줄 설명}. {트리거 조건 요약}.
---

# {스킬 한국어 제목}

> **입력 인자**: `/{skill-name}` 뒤에 `{인자 형식}` 형식으로 입력 (생략 시 기본값)
> **도구 범위**: {해당 시에만}

입력 인자를 {처리 방식}.

## 실행 시점

- {트리거 조건 1}할 때
- {트리거 조건 2}한 후
- {트리거 조건 3}하기 전

## 참조

| File | Purpose |
|------|---------|
| `{실제/파일/경로}` | {이 파일의 역할} |

## 워크플로우

### 1. {첫 번째 단계}

{단계 설명}

- **PASS**: {통과 조건}
- **FAIL**: {실패 조건}

### 2. {두 번째 단계}

...

## 결과 출력

| 항목 | 결과 |
|------|------|
| ... | ... |

## 예외사항

다음은 **문제가 아닙니다**:

1. **{예외 제목}** — {왜 문제가 아닌지 설명}
2. **{예외 제목}** — {왜 문제가 아닌지 설명}

---

## Part B: 에이전트 생성 (`.kiro/agents/`)

에이전트는 스킬과 다른 시스템이다. 서브에이전트로 별도 컨텍스트 윈도우에서 격리 실행되며,
Kiro가 description을 기반으로 자동 위임한다. 에이전트 선택기에서 직접 골라 메인 에이전트로 쓸 수도 있다.

### 파일 구조
`.kiro/agents/{agent-name}.md` (단일 마크다운 파일 — frontmatter는 설정, 본문은 시스템 프롬프트)

- Markdown 에이전트 파일은 Kiro IDE와 Kiro CLI V3가 읽는다. CLI 2.x는 JSON 에이전트 파일(`.kiro/agents/{agent-name}.json`, 시스템 프롬프트는 `prompt` 필드)만 읽으므로, CLI 2.x를 쓰면 같은 내용을 JSON으로 만든다 ([설정 문서](https://kiro.dev/docs/custom-agents/configuration-reference/))

### YAML Frontmatter

---
name: {agent-name}
description: {자동 위임 트리거 조건을 포함한 구체적 설명}. {어떤 상황에서 사용하는지}.
tools: ["read", "shell"]
---

**필수 필드**:
- `name`: 파일명과 일치 (kebab-case, 예: `my-agent` → `my-agent.md`). 생략하면 파일명이 이름이 된다
- `description`: Kiro가 자동 위임 여부를 판단하는 기준. 구체적으로 작성할 것
- `tools`: 에이전트가 사용할 도구 선택자 배열. 목록에 없는 도구는 서브에이전트에서도 쓸 수 없다

**tools 선택자** (Claude Code 도구명 → Kiro):
| Claude Code | Kiro |
|-------------|------|
| Read, Grep, Glob | `read` |
| Write, Edit | `write` |
| Bash | `shell` |
| WebFetch, WebSearch | `web` |
| Task | `subagent` |
| MCP 도구 | `@서버명` 또는 `@서버명/도구명` |
- 모든 내장 도구는 `@builtin`, 전부는 `*`

**선택 필드** (필요한 것만 사용):
- `model`: Kiro 모델 ID (예: `claude-sonnet-4.6`). 생략하면 기본 모델을 쓴다
  - 에이전트 선택기에서 직접 쓸 때 적용된다. 단계별로 모델을 확실히 나누려면 Phase 9의 워크플로우 `modelId`를 쓴다
  - 사용 가능한 ID는 채팅의 `/model`로 확인. 없는 ID를 쓰면 첫 요청이 실패할 수 있다
- `permissions.rules`: 능력(capability) 단위 규칙 — `effect`는 `allow`(묻지 않고 실행)·`ask`(확인)·`deny`(차단)
  - 예: 감사 전용 에이전트에서 삭제 계열 셸 명령 차단
    permissions:
      rules:
        - capability: shell
          match: ["rm *", "git clean *", "git reset *"]
          effect: deny
  - 서브에이전트로 실행될 때는 부모 세션 정책과 비교해 더 엄격한 쪽이 적용된다 (에이전트의 allow가 부모에 없는 권한을 주지는 않음)
- `resources`: 시작 시 로드할 파일(`file://...`)과 스킬(`skill://.kiro/skills/{name}/SKILL.md`)
- `includeMcpJson`: 워크스페이스/사용자 `mcp.json`의 MCP 서버 포함 여부
- `welcomeMessage`: 에이전트 선택기에서 전환할 때 표시할 메시지

**Kiro에 없는 Claude Code 필드** (쓰지 말 것): `memory`, `background`, `isolation`, `maxTurns`, `skills`, `model: inherit`
- 스킬 주입(`skills`)은 `resources`의 `skill://`로 대체한다
- 세션 간 기억(`memory`)이 필요하면 PROGRESS.md 같은 파일에 기록하거나 `resources`에 knowledgeBase를 추가한다

### 에이전트 본문 작성 규칙

마크다운 본문은 에이전트의 **시스템 프롬프트**가 된다.
서브에이전트는 steering 파일과 워크스페이스는 공유하지만 메인 대화 내역은 받지 않으므로,
본문에 필요한 모든 지시사항을 포함해야 한다.

### 에이전트 템플릿

---
name: {agent-name}
description: {구체적 설명 — Kiro가 이 설명을 보고 자동 위임 여부를 결정한다}.
tools: ["read", "shell"]
---

# {에이전트 한국어 제목}

{에이전트의 목적과 자율 수행 범위}.

## 실행 시점

- {트리거 조건 1}
- {트리거 조건 2}
- {트리거 조건 3}

## 참조

| File | Purpose |
|------|---------|
| `{실제/파일/경로}` | {역할} |

## 워크플로우

### 1. 분석 (Analysis)
{현재 상태를 파악하는 단계}

### 2. 계획 (Planning)
{수행할 작업 목록을 도출하는 단계}

### 3. 실행 (Execution)
{실제 작업을 수행하는 단계}

### 4. 검증 (Validation)
{결과를 검증하는 단계}

### 5. 보고 (Report)
{결과를 사용자에게 보고하는 단계}

## 예외사항

다음은 **문제가 아닙니다**:

1. **{예외}** — {설명}
2. **{예외}** — {설명}

### description 작성 가이드

description은 Kiro가 자동 위임 여부를 결정하는 핵심이다.
구체적이고 명확하게 작성할수록 의도한 상황에서만 정확히 발동한다.

좋은 예:
- "전체 데이터셋 품질을 자동 점검합니다 — 샘플 수, 중복, 슬롯 커버리지, 문법 이슈를 종합 분석합니다."
- "코드 변경에 대한 테스트를 자동 생성합니다 — 변경된 함수를 분석하여 누락된 테스트 케이스를 추가합니다."

나쁜 예:
- "품질 점검" (너무 모호 — 어떤 품질? 어떻게?)
- "테스트 생성기" (언제 발동해야 하는지 불명확)

---

### 스킬 품질 기준 (모든 스킬이 충족해야 함)
- [ ] `name` 필드가 frontmatter에 존재하고 디렉토리명과 일치
- [ ] `description`이 트리거 상황 + 후속 작업 키워드(재실행/업데이트/수정)를 포함해 적극적으로 작성됨
- [ ] SKILL.md 본문이 500줄 이내 (초과 시 스킬 하위 `references/`로 분리)
- [ ] `## 실행 시점` 섹션에 3개 이상의 구체적 트리거 조건
- [ ] `## 참조` 섹션이 `| File | Purpose |` 테이블 형식
- [ ] 참조의 모든 파일 경로가 `ls`로 검증된 실제 경로
- [ ] 필수 섹션(실행 시점, 참조, 워크플로우, 결과 출력, 예외사항)이 모두 있음 (대체 이름 포함)
- [ ] 검증 스킬의 워크플로우에 PASS/FAIL 기준 명시
- [ ] `## 예외사항` 섹션에 2개 이상의 현실적인 면제 케이스
- [ ] 본문이 이 스킬과 이 프로젝트에 맞는 내용 (다른 스킬과 같은 문장 반복 없음)
- [ ] 일관된 마크다운 형식 (닫히지 않은 코드 블록 없음, 테이블 열 일치)
- [ ] frontmatter에 Claude Code 전용 필드(`argument-hint`, `allowed-tools`)가 없고, 본문에 `$ARGUMENTS`가 없음

### 에이전트 품질 기준 (모든 에이전트가 충족해야 함)
- [ ] `name` 필드가 frontmatter에 존재하고 파일명과 일치 (예: `my-agent` → `my-agent.md`)
- [ ] `description` 필드가 자동 위임 트리거 조건을 포함하여 구체적으로 작성됨
- [ ] `tools` 필드가 Kiro 선택자 배열로 존재 (예: `["read", "shell"]`)
- [ ] Claude Code 전용 필드(`memory`, `background`, `isolation`, `maxTurns`, `skills`, `model: inherit`)가 없음
- [ ] `## 실행 시점` 섹션에 3개 이상의 구체적 트리거 조건
- [ ] `## 참조` 섹션이 `| File | Purpose |` 테이블 형식
- [ ] 워크플로우가 5단계 (분석→계획→실행→검증→보고) 구조
- [ ] `## 예외사항` 섹션에 2개 이상의 현실적인 면제 케이스
- [ ] 본문에 에이전트가 자율 수행하는 데 필요한 모든 지시사항 포함

---

## Part C: 기본 포함 정리 세트 (코드 개발형 기본 생성)

코드 개발형 프로젝트에는 아래 3개 스킬 + 1개 에이전트를 **기본으로 생성**한다.
분석·문서형은 Phase 4의 대체 세트를 따른다 (`cleanup-auditor`만 읽기 전용판으로 만들고, 5단계 중 1~3단계만 쓴다).
모두 `.kiro/steering/safe-cleanup-strategy.md`(Phase 6에서 생성)의 5단계 안전 모델을 따른다.

### 기본 스킬 (`.kiro/skills/`)

| 스킬 | 카테고리 | 역할 | PASS/FAIL 기준 |
|------|---------|------|----------------|
| `cleanup-deadcode` | 정리 | 미사용 import·변수·함수, 도달 불가 분기 정리 | 제거 후 테스트 전체 PASS + 린트 통과 |
| `cleanup-files` | 정리 | 고아 파일·빈 폴더·임시/중복 파일 정리 | 제거 후 빌드 PASS + import 그래프 무결 |
| `refactor-safe` | 리팩토링 | 동작 보존 소규모 리팩토링(중복 추출·네이밍·함수 분리) | 리팩토링 전후 테스트 결과 동일(기준선과 일치) |

### 기본 에이전트 (`.kiro/agents/`)

| 에이전트 | 역할 | 자동 위임 트리거 |
|---------|------|-----------------|
| `cleanup-auditor` | 코드베이스 전반의 죽은 코드/파일/기술부채를 자율 감사 → 신뢰도 등급별 정리 후보 리포트 (발굴·제안만, 삭제 안 함) | "정리"·"리팩토링"·"죽은 코드"·"기술부채" 질문 / PR 생성 전 / 정기 점검 |

### 안전 우선 5단계 정리 모델 (모든 정리 스킬·에이전트의 필수 규칙)

| 단계 | 동작 | 도구 권한 |
|------|------|----------|
| 1. 탐지 (Detect) | 읽기 전용 스캔 — 후보 목록화 | `read`, `shell` (수정 없음) |
| 2. 분류 (Classify) | 신뢰도 3등급: 🟢 확실 / 🟡 의심 / 🔴 보류(동적참조 의심) | — |
| 3. 격리 (Quarantine) | 즉시 삭제 ❌ → 리포트 + PLAN.md 항목으로 승인 대기 | — |
| 4. 검증 (Verify) | 제거 직후 빌드+테스트 → 전체 PASS여야 유효, 실패 시 즉시 롤백 | `shell`, `write` |
| 5. 제거 & 보고 (Remove) | PASS 시 확정, PROGRESS.md 기록 | `write`, `shell` |

**불변 규칙**: 자동 삭제 금지 · 생성 산출물 디렉토리(`data/`·`dist/`·`build/`)는 정리 제외(소스 재생성 대상) · 🔴 보류 등급은 사용자 명시 승인 없이 손대지 않음 · 동적 참조 진입점(리플렉션/DI/플러그인/엔트리포인트)·공개 API·설정·테스트 픽스처는 면제. 역할 분담은 `cleanup-auditor`(자율 발굴) → `cleanup-*`/`refactor-safe`(검증하며 실제 처리)로, `quality-auditor`↔`verify-*` 구조와 동일하다.

> **Kiro 권한으로 강제**: `cleanup-auditor`는 `tools: ["read", "shell"]`로 두고, `permissions`에 삭제 계열 셸 명령(`rm *`, `rmdir *`, `git rm *`, `git clean *`, `git checkout *`, `git reset *`)을 `deny`로 넣어 "삭제 안 함" 규칙을 설정으로도 막는다.

> **검증 루프 분리 주의**: 정리 스킬은 `cleanup-*` 네임스페이스를 쓰며 `verify-*`가 아니므로, Phase 7의 `verify-implementation` 자동 검증 루프에 포함되지 않는다(의도된 설계 — 정리는 명시 호출/감사로만 발동).

---

## Part D: 기본 포함 엔지니어링 워크플로우 세트 (코드 개발형 기본 생성)

AI 코딩의 대표적 실패 모드(요구사항 오정렬 · 피드백 루프 부재)를 막기 위해, 아래 3개 스킬을 **기본으로 생성**한다.
분석·문서형은 `clarify-requirements`만 그대로 두고, `tdd`는 빼고, `diagnose-bug`는 정적판(수정 없이 원인 추적·수정 제안)으로 만든다.
(mattpocock/skills의 grilling · TDD · bug-diagnosis 패턴을 이 패키지의 한국어 품질 기준 포맷으로 재작성한 것 — 스킬 파일을 그대로 복사하지 않고 패턴만 내재화한다.)

| 스킬 | 카테고리 | 역할 | PASS/FAIL 기준 |
|------|---------|------|----------------|
| `clarify-requirements` | 요구사항 정렬 | 모호한 작업을 실행 전 3~5개 질문으로 사용자와 정렬(grilling). 가정을 명시하고 수용 기준을 확정 | 수용 기준(무엇이 완료인가)이 사용자 승인으로 확정됨 |
| `tdd` | 품질 검증 | 구현 전 실패하는 테스트 작성 → 최소 구현 → 리팩토링 (Red-Green-Refactor) | 테스트가 먼저 실패(Red) 후 통과(Green)함이 증거로 확인 |
| `diagnose-bug` | 분석 & 진단 | 증상 → 재현 → 가설 → 근본원인 격리 → 최소 수정. grep 전 `graphify query`/`explain`으로 연관 구조 파악 | 재현 가능한 원인이 특정되고 수정 후 재현 케이스가 통과 |

**핵심 규칙**:
- `clarify-requirements`는 auto-work(Phase 8)의 작업 실행 **직전 게이트**로 삽입 — 수용 기준이 불명확한 항목은 정렬 없이 실행하지 않는다.
- `tdd`·`diagnose-bug`는 기존 `verify-*`(사후 검증)와 **상보적** — 선행(test-first)·근본원인(root-cause) 관점을 담당하며, `verify-implementation` 검증 루프에 종속되지 않고 명시 호출된다.
- 세 스킬 모두 Phase 6의 `CONTEXT.md`(도메인 용어집)를 참조하여 프로젝트 용어로 소통 — 재설명·장황함을 줄인다.

---

## Part E: 기본 포함 사람 일 관리 세트 (모든 프로젝트 공통 생성)

AI가 할 일과 사용자가 할 일이 한 목록에 섞이면, 에이전트가 사람 일(발송·승인)을 대신하려 하거나 사용자가 자기 차례를 놓친다. 아래 스킬로 두 목록을 나누고, 다른 사람에게 받을 자료·회신이 있으면 요청 관리까지 묶는다.
템플릿과 검사 스크립트는 이 가이드 폴더의 `templates/`에 있다. 스크립트는 그대로 복사하고, SKILL.md는 `{…}` 자리를 프로젝트 값으로 바꾼다.

| 스킬 | 만드는 경우 | 역할 | PASS/FAIL 기준 |
|------|-----------|------|----------------|
| `user-tasks` | 모든 프로젝트 | USER_TASKS.md 보기(기한순·D-day), 완료(행 삭제 → PROGRESS 기록 → PLAN `[사용자]` 번호 정리 → 풀린 AI 작업 제안), 추가(다음 번호), `--check` | `user_tasks.py check` FAIL 0 (없는 번호를 가리킴, `[사용자]` 줄에 번호도 '없음'도 없음, '초안' 묶음에 발송 행 없음) |
| `track-request` | REQUESTS.md를 쓸 때 | 초안 저장·발송·회신·해소·기한 변경 이벤트마다 REQUESTS·BACKLOG·PLAN·초안 머리말·USER_TASKS를 한 번에 고침, `--check` | `check_requests.py` FAIL 0 (범례 밖 상태, 날짜 없는 상태, 해소 위치, 묶음 상태 규칙, 같은 ID) |
| `draft-message` | 담당자에게 요청·보고를 자주 쓸 때 | 메일·메신저 초안. 요청마다 맥락(왜 묻는지·지금 아는 것·답이 없으면·선택지) 점검표, 승인 뒤 저장, 발송 안 함 | 맥락 점검표에 빈칸 없음 |

**흐름**: `draft-message`(초안 저장) → `track-request`(REQUESTS 묶음 '초안' + USER_TASKS 발송 행) → 사용자가 보내고 "보냈어" → `track-request`(발송, 발송 행 닫음) → "회신 왔어" → `track-request`(회신·해소, BACKLOG Unblock trigger 점검) → 풀린 AI 작업

**핵심 규칙**:
- 사람 일은 대신하지 않는다. 메시지 발송, 비용이 드는 실행, 자격 증명 입력, 판정은 USER_TASKS 행으로 남기고 에이전트는 "초안 준비"까지만 한다
- 한 사실은 한 곳에만 적는다: 요청 상태는 REQUESTS, 막힌 작업은 BACKLOG, 사용자 행동은 USER_TASKS. 서로 번호(M, BL, H)로만 가리킨다
- 기계 검사(상태 값, 번호 연결, 기한 경과)는 스크립트가 하고, 문서 사이 의미 대조는 스킬이 한다. 이벤트 반영은 수정안을 보여 주고 승인 뒤 한 번에 쓰며, 쓰기 직전 다시 읽어 다른 세션의 변경이 보이면 멈춘다
- `status`는 `user_tasks.py list --summary`로 "사용자 할 일" 한 줄(7일 안 기한)을 보여 주고, REQUESTS를 쓰면 `check_requests.py --summary`로 기한 경과도 센다. `auto-work`는 Phase 8 규칙대로 `[사용자]` 번호가 있는 일을 건너뛴다
- 별도 에이전트는 두지 않는다. 기계 검사는 스크립트로 충분하고, 반영은 승인을 받아 메인 대화에서 쓰는 일이라 별도 컨텍스트의 이점이 작다. 스킬 도구 범위를 강제할 필요가 없으므로 Part B의 `tools`·`permissions`도 쓰지 않는다

---

생성 후 `.kiro/steering/agent-rules.md`의 "Custom Skills & Agents" 섹션에 스킬/에이전트 목록 테이블을 추가해줘.
스킬은 `.kiro/skills/` 하위, 에이전트는 `.kiro/agents/` 하위에 각각 정리.
```

---

## Phase 6: 레퍼런스 문서 구성

```
스킬과 에이전트가 공유할 참조 문서를 `.kiro/steering/` 디렉토리에 생성해줘.

### 필수 레퍼런스
1. **project-conventions.md** — 프로젝트 규칙, 코딩 컨벤션, 네이밍 규칙, 환경 설정
2. **skill-cross-reference.md** — 전체 스킬/에이전트 인덱스 + 의존 관계 매트릭스
3. **safe-cleanup-strategy.md** — 정리·리팩토링 안전 5단계 모델, 신뢰도 등급(🟢/🟡/🔴), 언어별 탐지 도구 매핑, 면제 패턴 (Phase 5 "기본 포함 정리 세트"의 단일 진실 원천 — 모든 `cleanup-*`·`refactor-safe`·`cleanup-auditor`가 참조)
4. **CONTEXT.md** — 프로젝트 고유 **도메인 용어·개념·약어 사전**. 스킬/에이전트가 참조하여 일관된 용어로 소통 → 세션마다 재설명·장황함 감소 (mattpocock/skills의 `CONTEXT.md` 패턴). Phase 5 "기본 포함 엔지니어링 워크플로우 세트"가 참조하며, 새 용어가 등장하면 갱신한다.

### 선택적 레퍼런스 (프로젝트 성격에 따라)
- **agent-definitions.md** — 에이전트 워크플로우 상세 정의
- **{domain}-guide.md** — 도메인별 가이드 (예: augment-domains.md, api-endpoints.md)

### Kiro steering 형식
- 모든 레퍼런스 파일 맨 위에 아래 frontmatter를 넣어 항상 로드되지 않게 한다 (always로 두면 매 대화 토큰을 소모):
  ---
  inclusion: manual
  ---
- manual steering은 스킬·에이전트가 경로로 읽고, 사용자는 채팅에서 `#파일명`(예: `#CONTEXT`)으로 첨부한다
- (선택) CONTEXT.md처럼 관련 요청에 자동으로 붙이고 싶은 문서는 `inclusion: auto` + `name` + `description`으로 바꿀 수 있다

### 분석·문서형 프로젝트
- `safe-cleanup-strategy.md`는 1~3단계(탐지·분류·보고)만 쓰는 읽기 전용판으로 만든다
- `project-conventions.md`에는 코딩 컨벤션 대신 분석 문서 저장 위치, 근거 표기 형식(`파일 + 행`), 확인 수준 표기, 문체를 적는다
- 용어집이나 코드 정의서가 이미 있으면 `CONTEXT.md`는 내용을 복사하지 말고 그 문서를 가리키고, 분석 중에 새로 생긴 용어만 담는다

### 규칙
- 스킬/에이전트의 `## 참조` 테이블에서 이 레퍼런스 문서를 참조
- 레퍼런스 문서가 변경되면 참조하는 스킬/에이전트도 함께 업데이트
- 프로젝트의 단일 진실 원천(Single Source of Truth) 역할
```

---

## Phase 7: 검증 및 유지보수 루프

```
스킬/에이전트 시스템의 자기 유지보수를 위한 3개의 메타 스킬을 생성해줘 (4번은 해당할 때만):

### 1. verify-implementation (통합 검증 오케스트레이터)
- 프로젝트에 등록된 모든 `verify-*` 스킬을 순차 실행
- 각 스킬의 Workflow에 정의된 검사를 실행하고 PASS/FAIL 판정
- 각 스킬의 예외사항을 참조하여 false positive 방지
- 발견된 이슈에 수정 방법을 제시하고, 사용자 승인 후 수정 적용
- 수정 후 재검증으로 Before/After 비교

### 2. manage-skills (스킬/에이전트 유지보수)
- 현재 세션의 git 변경사항을 분석 (Git 작업 폴더가 아니면 4번의 기준선 manifest 비교와 파일 수정 시각 `find <폴더> -newermt <날짜>`로 대체)
- 변경된 파일이 기존 스킬(`.kiro/skills/`) 및 에이전트(`.kiro/agents/`)의
  커버리지에 포함되는지 매핑
- 커버되지 않는 변경 → 기존 스킬/에이전트 UPDATE 또는 새로 CREATE 제안 (CREATE 전 기존 항목과 중복 검토 필수)
- 스킬 생성/수정 시 스킬/에이전트 생성 단계에서 정의된 품질 기준을 강제 적용 (스킬/에이전트 각각의 기준)
- **트리거 검증**: description 변경 시 should-trigger 쿼리(트리거해야 하는 다양한 표현)와
  should-NOT-trigger 쿼리(키워드는 유사하지만 다른 스킬이 적합한 near-miss)를 각 3개 이상 점검 —
  기존 스킬과의 트리거 충돌 여부도 함께 확인
- **수정 게이트 (microsoft/SkillOpt 패턴)**: 스킬/에이전트 본문 수정은 전체 재작성 금지 —
  add/delete/replace 최소 단위(bounded edit)로만 수정하고, 1회 유지보수에서 스킬당 최대 3개 edit로 제한
  (초과분은 다음 유지보수로 분할하여 각각 게이트 통과)
- 수정 수용 전 Before/After 점검: ① 개선 케이스(이번 수정이 해결해야 하는 과거 실패 상황 1개+)와
  ② 회귀 케이스(기존에 잘 동작하던 대표 상황 2개+)를 먼저 정의하고,
  수정본이 ①을 해결하면서 ②를 깨뜨리지 않을 때만 수용 — 회귀가 발견되면 수정을 폐기하고 더 작은 edit로 재시도
- 수정 후 본문이 불필요하게 늘어나지 않도록 add/delete 균형 유지 —
  500줄 한도와 별개로, 수정 누적으로 인한 스킬 비대화를 방지
- **세션 기록 스캔 (SkillOpt-Sleep 패턴)**: 주기 점검 시 PROGRESS.md의 스킬 실행 결과(성공/실패/우회)를 스캔하여
  반복 실패하거나 사용자가 우회하는 스킬을 개선 후보로 staged proposal 제안 (제안만 — 적용은 사용자 승인 후)
- 생성 후 `agent-rules.md`, verify-implementation, manage-skills 자체를 자동 업데이트
- **BACKLOG 승격 후보 점검**: 변경된 파일이 BACKLOG.md 항목의 Unblock trigger를 충족하는지 매핑하고,
  충족된 항목이 있으면 PLAN.md 승격 후보로 사용자에게 보고 (자동 이동은 금지)

### 3. archive-progress (PROGRESS.md 월별 분할 보관)
- PROGRESS.md를 스캔하여 세션 entries의 날짜(`### YYYY-MM-DD` 헤더)를 추출
- 당월(현재 YYYY-MM)이 아닌 entries를 월별로 그룹화
- 각 월(YYYY-MM)에 대해 `.kiro/progress/YYYY-MM.md` 파일 생성 또는 append:
  - 파일 헤더: `# PROGRESS Archive YYYY-MM`
  - 해당 월의 세션 entries를 그대로 이동 (날짜 역순 유지)
- 이동된 entries는 PROGRESS.md에서 제거 — "이번 달 세션 요약" 섹션은 당월만 유지
- 자동 실행 금지 — 항상 이동 대상 목록을 사용자에게 보여주고 승인 후 실행
- 옵션 `--dry-run`: 이동 대상만 보고하고 실제 이동은 하지 않음
- 옵션 `--month YYYY-MM`: 특정 월만 archive (테스트/수동 보정용)

### 4. verify-baseline-integrity (선택: 분석 기준 고정 / Git 없는 작업 폴더)
분석·문서형처럼 특정 시점의 소스를 기준으로 행 번호를 인용하거나, 작업 폴더가 Git이 아닌 다운로드본일 때 만든다.
- 기준 폴더의 모든 파일에 대해 Git blob hash(`git hash-object`와 같은 값)를 계산해 manifest(`.kiro/baseline/<이름>.sha1`)로 저장
- 검사: 현재 해시와 비교해 CHANGED / MISSING / ADDED가 하나라도 있으면 FAIL
- FAIL이면 파일을 되돌리거나 manifest를 다시 만들지 말고 보고만 한다. 새 기준 manifest는 사용자 승인 후에만 만든다
- 실행 시점: 세션 시작, 분석서 작성 전, 제출 전 (verify-implementation이 함께 실행)
- 스크립트는 표준 라이브러리만 쓴다 (실행 환경이 갖춰지지 않은 PC에서도 돌아야 함)
- `.kiro/skills/verify-baseline-integrity/`가 이미 있으면(가이드의 템플릿을 복사해 둔 경우) 그것을 프로젝트 값으로 채우고, 없으면 같은 동작으로 새로 만든다
- 기준 커밋을 아는 경우, 처음 만들 때 한 파일 이상을 `git hash-object` 값과 대조해 manifest가 그 커밋과 같은지 확인한다

### 피드백 반영 경로 (revfactory/harness 진화 메커니즘)

스킬/에이전트 시스템은 정적 산출물이 아니라 피드백으로 진화하는 시스템이다.
사용자 피드백을 받으면 유형별로 수정 대상을 특정하여 반영한다:

| 피드백 유형 | 수정 대상 | 예시 |
|-----------|----------|------|
| 결과물 품질 | 해당 스킬의 워크플로우/기준 | "검증이 피상적" → PASS/FAIL 기준 강화 |
| 에이전트 역할 | 에이전트 정의 `.md` | "보안 검토도 필요" → 에이전트 추가 |
| 워크플로우 순서 | 관련 스킬의 단계 구성 | "검증을 먼저 해야" → Step 순서 변경 |
| 트리거 누락 | 스킬 description | "이 표현으로 하면 작동 안 함" → description 확장 |

- 반영한 변경은 `agent-rules.md` 하단 **변경 이력** 테이블(`| 날짜 | 변경 내용 | 대상 | 사유 |`)에 기록 —
  어떤 방향으로 진화했는지 추적하고 퇴행(regression)을 방지
- 피드백 반영 수정도 manage-skills의 **수정 게이트**를 동일하게 통과해야 한다 —
  bounded edit + 개선/회귀 케이스 Before/After 점검 (microsoft/SkillOpt 패턴)
- 같은 유형의 피드백이 2회 이상 반복되거나, 사용자가 스킬을 우회해 수동 작업하는 패턴이 보이면
  명시 요청이 없어도 선제적으로 스킬/에이전트 개선을 제안

### 유지보수 트리거
- 새 기능 구현 후
- PR 생성 전
- 주기적 정기 점검
- 세션 시작 시 PROGRESS.md에서 당월 이외 entries가 발견되면 `/archive-progress` 사용 제안
```

---

## Phase 8: 자율 반복 워크플로우

```
AI가 반복적으로 작업을 수행할 수 있는 자율 워크플로우 스킬을 생성해줘:

### auto-work (자율 작업 루프)
1. **BACKLOG 점검**: BACKLOG.md의 Unblock trigger를 점검하고, 새로 해소된 항목이 있으면
   사용자에게 PLAN.md 승격 여부를 묻고 응답 후에만 이동 (응답 없으면 BACKLOG에 잔류)
2. **PROGRESS archive 점검**: PROGRESS.md의 세션 날짜를 점검, 당월 이외 entries가 있으면 archive 후보로 보고 (자동 이동 금지)
3. PLAN.md에서 미완료 작업 중 우선순위가 가장 높고, 다른 세션·도구가 [~]로 잡지 않은 것을 선택 — 항목의 `[사용자]` 줄에 번호(USER_TASKS.md `H-NN`)가 있으면 그 사용자 일에 기대지 않는 부분만 처리하고, 남는 게 없으면 "사용자 대기(H-NN)"로 건너뜀
4. **요구사항 게이트**: 선택한 작업의 수용 기준이 모호하면 `/clarify-requirements`로 사용자와 정렬한 뒤 진행 (명확하면 건너뜀 — 오정렬로 인한 재작업 방지)
5. **이해 단계**: 관련 코드 구조를 grep 전에 `graphify query`/`explain`으로 파악 (Graphify 미설치 시 grep/read로 대체)
6. 항목을 [~](담당자 표기, 여러 도구가 함께 쓰면 `[~] (kiro)`)로 바꾸고, 해당 작업에 적합한 스킬/에이전트가 있으면 호출, 없으면 직접 수행
7. 작업 진행 중 외부 의존성으로 막히면 [!] 표시 후 BACKLOG.md로 이동 (Blocker/Unblock trigger 명시). 사람만 할 수 있는 일(발송·승인·로그인·판정)이 생기면 BACKLOG가 아니라 USER_TASKS.md에 행을 더하고 PLAN `[사용자]` 줄에 번호를 적음
8. 작업 완료 후 관련 테스트/검증을 실행
9. **PROGRESS.md에 세션 기록 추가 후 PLAN.md에서 해당 항목 줄을 즉시 삭제** (BACKLOG 이동/승격 사실 포함, [x] 표시 금지)
   — 세션 기록에는 **사용한 스킬/에이전트와 실행 결과(성공/실패/우회)**를 포함 (manage-skills의 세션 기록 스캔 데이터가 됨)
10. 다음 작업이 있으면 1로 돌아감 (--max-tasks N으로 반복 횟수 제한)

### 실행 플로우
BACKLOG/PROGRESS archive 점검 → PLAN.md 읽기 → 작업 선택 → **요구사항 게이트(clarify)** → **이해(graphify query)** → 실행 → 검증 → PROGRESS 기록 + PLAN 항목 삭제 → (반복)

### 안전장치
- `--max-tasks N`: 최대 N개 작업 후 중지 (기본 3, 셋업 직후 첫 실행은 1건)
- 테스트/검증 실패 시 해당 작업을 [!] 상태로 표시하고 실패 근거를 남긴 뒤 다음 작업으로
- 같은 작업은 한 실행에서 두 번 넘게 다시 시도하지 않음
- commit, push, 배포, 메시지 발송, 비용이 드는 외부 호출은 사용자가 그 작업을 요청했을 때만 (작업 승인은 이런 외부 작업 승인을 포함하지 않음). 요청이 없으면 USER_TASKS.md에 승인 행으로 남김
- 외부 의존성 차단 시 BACKLOG.md로 이동 (자동 진행 금지)
- BACKLOG → PLAN 승격은 사용자 승인 필수 (자동 승격 금지)
- 에이전트 실행은 병렬 최대 3개로 제한
- 각 반복마다 사용자 확인이 필요하면 --interactive 플래그
```

---

## Phase 9 (선택): 작업별 모델 분담 워크플로우

계획·구현·검증·피드백 판단을 서로 다른 모델에 맡기고 싶을 때 Kiro 워크플로우 레시피를 만든다.
레시피는 단계마다 `modelId`를 지정할 수 있고, 각 단계는 새 컨텍스트에서 실행되므로 검증자가 구현자의 추론을 물려받지 않는다.

```
`.kiro/workflows/plan-implement-verify.workflow.json` 워크플로우 레시피를 만들어줘.

- inputs: task (prompt)
- 레시피 기본 modelId: {계획 모델 ID}
- 레시피 최상위에 `"effortLevel": "high"`를 지정한다. 검증·피드백 반영을 포함한 모든 단계가 상속하도록 단계별 `effortLevel`은 생략한다.
- 산출물 디렉토리: .kiro/workflow-output/ (.gitignore에 추가)

단계:
1. plan — agent: wf-planner, modelId: {계획 모델 ID}
   - 소스 수정 없이 .kiro/workflow-output/plan.md 작성: 변경할 파일, 단계, 수용 기준, 테스트 명령(tech.md 기준)
   - 수용 기준을 정할 수 없으면 send_message severity warning으로 질문
   - artifacts: plan
2. implement — agent: wf-coder, modelId: {구현 모델 ID}
   - 이전 실행의 review/triage 파일을 지우고 plan.md대로 구현, 테스트 전체 PASS 확인
   - git commit/push 금지
3. verify-loop — type: repeat, maxIterations: 3, onMaxIterations: pause
   - stopCondition: fileCheck .kiro/workflow-output/triage.json 의 done == true
   3-1. verify — agent: semantic_reviewer, modelId: {검증 모델 ID}
        - 코드 수정 금지. `git diff HEAD` + untracked 새 파일을 plan.md의 수용 기준과 대조
        - review.md + review.json({verdict: APPROVED|CHANGES_REQUESTED, findings: [{id, severity, file, issue, evidence, suggestion}], reviewDoc})
        - 판정과 관계없이 send_message severity success로 종료
        - artifacts: review
   3-2. triage — agent: wf-coder, modelId: {판단 모델 ID}
        - finding마다 코드를 직접 확인해 ACCEPT / REJECT / DEFER 판정 (검증자 주장을 그대로 믿지 않음)
        - ACCEPT만 최소 변경으로 반영하고 테스트 전체 PASS 확인, git commit/push 금지
        - triage.md에 회차별 판정 표(| ID | 판정 | 이유 | 변경 파일 |) 누적, DEFER는 PLAN/BACKLOG 후보로 표에만 기록
        - triage.json({verdict, accepted, rejected, deferred, testsPassed, done}) 덮어쓰기
          done = (accepted == 0 && testsPassed) — 반영한 변경이 있으면 다시 검증받음

만든 뒤 validate_workflow로 검사하고 오류와 경고를 모두 보고해. 실행은 하지 마.
```

### 모델 ID 예시

| 역할 | 예시 모델 | modelId |
|------|----------|---------|
| 계획 · 구현 · 피드백 판단 | Claude Opus 5.5 | `claude-opus-5.5` |
| 검증 | GPT 6.2 Astra | `gpt-6.2-astra` |

> 전체 예시: [`examples/bmw-ml-dataset/.kiro/workflows/plan-implement-verify.workflow.json`](examples/bmw-ml-dataset/.kiro/workflows/plan-implement-verify.workflow.json)

### 실행
- Kiro IDE: 채팅에서 "plan-implement-verify 레시피로 {작업 설명} 실행해줘" → 채팅 위 Workflows에서 단계별 진행 확인
- Kiro CLI: `/workflow run plan-implement-verify --task "{작업 설명}"`
- 워크플로우 기능이 켜져 있어야 한다. 워크스페이스의 `.kiro/workflows/` 레시피는 워크스페이스를 신뢰(trust)한 뒤에 로드된다

### 핵심 원칙
- **추론 강도**: 레시피 기본값은 `high`다. 한 단계에 다른 값을 지정하면 그 단계만 바뀐다. 모델이 `high`를 지원하지 않으면 Kiro는 해당 모델의 기본값을 쓴다 ([워크플로우 작성 문서](https://kiro.dev/docs/workflows/authoring/)).
- **모델 결정 순서**: 단계 `modelId` → 레시피 `modelId` → 레시피를 실행한 부모 세션의 모델 → 단계 에이전트의 기본값. 에이전트 파일의 `model`은 순위가 가장 낮아 부모 세션 모델에 덮이므로, 모델을 고정하려면 **단계마다 `modelId`를 적는다**
- **ID 확인 필수**: 없는 ID는 검사에서 경고만 나고 그 단계의 첫 모델 호출에서 실패한다 (대체 모델 없음). 실행 전에 채팅의 `/model`과 `validate_workflow`로 확인한다
- **서브에이전트로는 대체하지 않는다**: IDE에서 커스텀 에이전트를 서브에이전트로 부를 때 `model` 필드가 무시된다는 이슈가 보고되어 있다 ([kirodotdev/Kiro#6637](https://github.com/kirodotdev/Kiro/issues/6637)). 모델 분담은 워크플로우 레시피로 한다
- **검증자는 판정만, 반영은 판단 단계가 결정**: 검증 모델의 오탐을 그대로 반영하지 않도록 triage가 근거를 확인하고, 거절 이유를 triage.md에 남긴다
- **반복 상한**: `maxIterations: 3`, 상한에 닿으면 `pause`로 멈추고 사용자가 결정한다
- **단계 에이전트**: `wf-planner`, `wf-coder`, `semantic_reviewer`는 Kiro에 내장된 레시피용 에이전트라 파일을 만들 필요가 없다. 워크플로우 기능이 켜져 있을 때만 쓸 수 있고, 목록은 클라이언트 버전에 따라 다르다. 커스텀 에이전트(예: `doc-reviewer`)를 쓰면 `.kiro/agents/`에 파일이 있어야 한다. `validate_workflow`는 모르는 에이전트 이름을 잡지 못하고 run을 시작할 때 실패하므로, 파일이 있는지 직접 확인한다 ([워크플로우 작성 문서](https://kiro.dev/docs/workflows/authoring/))
- **Git이 아닌 폴더**: 코드형 verify는 `git diff HEAD`로 변경을 본다. Git 작업 폴더가 아니면 문서 검토형 변형을 쓰거나, implement 단계 시작 때 Phase 7의 `baseline.py create`로 작업 전 스냅샷(`.kiro/workflow-output/before.sha1`)을 만들고 verify가 `baseline.py check` 결과의 CHANGED·ADDED 파일을 검토 대상으로 삼도록 프롬프트를 바꾼다
- **GPT 6.2 Astra 제약** (2026-12 기준 [Kiro 모델 문서](https://kiro.dev/docs/models/). 모델 ID는 공개 문서에 없으므로 `/model`로 확인):
  - Kiro Enterprise 조직 대상 Preview(Experimental)이며 접근이 제한됨. 관리자가 모델 승인 목록에 추가해야 보인다
  - Preview 모델은 "Kiro Excluded Model"이라 AWS Service Terms의 출력물 면책(50.10)이 적용되지 않음
  - 추론은 US 지역에서만 처리됨
  - 비용 배수 7.2x (272K 토큰 초과 요청은 14.4x). Opus 5.5는 2.0x이므로 검증 단계에는 diff만 넘긴다
  - 접근 권한이 없으면 verify 단계의 `modelId`만 다른 모델로 바꾼다. 구현 모델과 다른 제공사의 모델을 고르면 검증 관점이 겹치지 않는다

### 변형: 문서 검토형 (분석·문서형 프로젝트)

코드 대신 분석서 섹션을 만들 때는 구현 단계를 "섹션 작성"으로, 검증 단계를 "근거 대조 검토"로 바꾸고, 마지막에 확정본 반영 단계를 둔다.

```
`.kiro/workflows/doc-section-review.workflow.json` 워크플로우 레시피를 만들어줘.

- inputs: task (prompt — 쓸 섹션과 범위), doc_path (string — 반영할 분석서 경로)
- 레시피 최상위에 `"effortLevel": "high"`를 지정한다. 검증·피드백 반영을 포함한 모든 단계가 상속하도록 단계별 `effortLevel`은 생략한다.
- 산출물 디렉토리: .kiro/workflow-output/ (작업 중 사본)
- 검증 단계용 읽기 전용 에이전트 .kiro/agents/doc-reviewer.md가 없으면 먼저 만들어 (tools: ["read"]만. 셸 없이 read_file·grep_search·file_search로 확인하고, 스크립트 검사는 작성·판단 단계가 실행)

단계:
1. plan — agent: wf-planner, modelId: {계획 모델 ID}
   - 문서·소스 수정 없이 plan.md 작성: 읽을 파일과 행 범위, 답할 질문(완료 기준), 실행해야만 알 수 있어 "미측정"으로 둘 항목
   - 기준선 검사 스킬이 있으면 먼저 실행하고, FAIL이면 send_message severity error로 중단
   - artifacts: plan
2. draft — agent: wf-coder, modelId: {작성 모델 ID}
   - section.md에 초안 작성. 분석 대상은 읽기만 하고, 주장마다 `파일 행` 근거와 확인 수준 표시
   - 문서 검증 스킬(verify-*)이 있으면 실행해 FAIL을 고침
   - artifacts: section
3. review-loop — type: repeat, maxIterations: 3, onMaxIterations: pause
   - stopCondition: fileCheck .kiro/workflow-output/triage.json 의 done == true
   3-1. verify — agent: doc-reviewer, modelId: {검증 모델 ID}
        - 파일 수정 금지. 숫자·결함 주장부터 소스 행과 대조
        - 결과는 파일로 쓰지 말고 최종 응답 JSON 하나로:
          {verdict, findings: [{id, severity, location, issue, evidence, suggestion}], checked_claims}
        - 이전 회차 triage.md에서 REJECT된 지적은 새 근거가 없으면 다시 내지 않음
   3-2. triage — agent: wf-coder, modelId: {판단 모델 ID}
        - {{verify.output}}의 지적마다 소스 행을 직접 읽고 ACCEPT / REJECT / DEFER
        - ACCEPT만 section.md에 반영하고 문서 검증 재실행
        - triage.md에 회차별 판정 표 누적, triage.json({accepted, rejected, deferred, checkPassed, done}) 덮어쓰기
          done = (accepted == 0 && checkPassed). 검토 결과가 JSON으로 읽히지 않으면 done = false
4. finalize — agent: wf-coder, modelId: {판단 모델 ID}
   - section.md를 {{doc_path}}의 같은 제목 섹션에 교체하거나 끝에 추가 (다른 섹션은 건드리지 않음)
   - PROGRESS.md에 기록(회차별 판정 수, DEFER 항목)하고 PLAN.md 해당 줄 삭제

만든 뒤 validate_workflow로 검사하고 오류와 경고를 모두 보고해. 실행은 하지 마.
```

| 코드형 레시피와 다른 점 | 이유 |
|------------------------|------|
| 검증을 `tools: ["read"]`만 가진 커스텀 에이전트에 맡긴다 | 검증자가 문서나 소스를 고치지 못하게 설정으로 막음. `shell`을 주고 금지 명령 목록(deny)으로 막는 방식은 리다이렉트·`tee`·`sed -i` 등 쓰기 수단을 다 막을 수 없다. 읽기 도구(`read_file`, `grep_search`, `file_search`)로 근거 대조는 충분하고, 스크립트 검사는 write 도구가 있는 작성·판단 단계가 실행한다 |
| 검증 결과를 파일 대신 응답 JSON으로 넘긴다 (`{{verify.output}}`) | 읽기 전용 에이전트는 결과 파일을 쓰지 않음. 단계는 응답을 마치면 끝나므로 send_message가 없어도 됨 |
| 판단 기준이 "테스트 PASS"가 아니라 "근거 행이 주장과 맞는가" | 실행 환경이 없어도 판단할 수 있음 |
| finalize 단계에서 확정본에 반영 | 작업 중 사본(`.kiro/workflow-output/`)과 제출 문서를 분리 |

> 템플릿: [`templates/workflows/doc-section-review.workflow.json`](templates/workflows/doc-section-review.workflow.json), 검토 에이전트 [`templates/agents/doc-reviewer.md`](templates/agents/doc-reviewer.md)

---

## 전체 실행 순서 요약

```
Phase 1 → steering 생성: product / tech / structure / agent-rules (기존 업무 문서가 있으면 먼저 읽고 경로로 연결)
Phase 2 → PLAN.md + PROGRESS.md + BACKLOG.md + USER_TASKS.md (+ REQUESTS.md) 생성 (작업 리스트가 있으면 그것을 원본으로, 사람 일 분리)
Phase 3 → .gitignore 설정, 또는 작업 파일을 저장소 밖 워크스페이스 루트에 두기
Phase 4 → 프로젝트 유형 판단(코드 개발형 / 분석·문서형 / 혼합) → 스킬/에이전트 설계
Phase 5 → 스킬(.kiro/skills/) + 에이전트(.kiro/agents/) 생성 (구현 + 기본 포함 정리 세트 + 엔지니어링 워크플로우 세트: clarify-requirements/tdd/diagnose-bug + 사람 일 관리 세트: user-tasks, 선택 track-request/draft-message)
Phase 6 → 레퍼런스 문서 구성 (공유 지식 + safe-cleanup-strategy.md + CONTEXT.md 도메인 용어집)
Phase 7 → 검증/유지보수 메타 스킬 생성 (자기 유지 + 선택: Git 없는 폴더·분석 기준 고정용 기준선 검사)
Phase 8 → 자율 워크플로우 실행 (자동화)
Phase 9 → (선택) 작업별 모델 분담 워크플로우 레시피 (.kiro/workflows/: 코드형 plan-implement-verify / 문서 검토형 doc-section-review)
```

---

## Appendix A: 스킬 품질 체크리스트

스킬 생성/수정 시 아래 항목을 모두 확인:

| # | 항목 | 검증 방법 |
|---|------|----------|
| 1 | `name` 필드가 frontmatter에 존재 | `grep "^name:" SKILL.md` |
| 2 | `name`이 디렉토리명과 일치 | 디렉토리명 vs name 필드 비교 |
| 3 | `description` 필드가 존재하고 비어있지 않음 | `grep "^description:" SKILL.md` |
| 4 | `## 실행 시점` 섹션 존재 | `grep "## 실행 시점" SKILL.md` |
| 5 | 실행 시점에 3개 이상 트리거 조건 | bullet 항목 수 확인 |
| 6 | `## 참조` 섹션이 테이블 형식 | `\| File \| Purpose \|` 패턴 존재 |
| 7 | 참조의 파일 경로가 실제 존재 | 각 경로에 대해 `ls` 실행 |
| 8 | 워크플로우 단계가 순서대로 번호 매김 | `### Step N` 또는 `### N.` 패턴 |
| 9 | 검증 스킬에 PASS/FAIL 기준 존재 | 워크플로우 내 PASS/FAIL 키워드 |
| 10 | `## 예외사항` 섹션에 2개 이상 항목 | "다음은 **문제가 아닙니다**" 패턴 |
| 11 | 마크다운 형식 오류 없음 | 닫히지 않은 코드 블록, 깨진 테이블 |
| 12 | `description`이 트리거 상황 + 후속 키워드를 포함해 적극적(pushy)으로 작성됨 | 트리거 상황·후속 표현(재실행/업데이트) 명시 여부 |
| 13 | SKILL.md 본문이 500줄 이내 | `wc -l SKILL.md` (초과 시 references/ 분리) |
| 14 | (수정 시) bounded edit(최소 diff, 1회 최대 3개)이며 수정 게이트(개선 케이스 1개+ / 회귀 케이스 2개+ Before/After 점검)를 통과함 | 수정 diff 크기 + 점검 기록 확인 |
| 15 | `name`이 소문자·숫자·하이픈 64자 이내, `description`이 1024자 이내 | 글자 수 확인 |
| 16 | Claude Code 전용 필드(`argument-hint`, `allowed-tools`)가 없음 | `grep -E "^(argument-hint\|allowed-tools):" SKILL.md` 결과 없음 |
| 17 | 본문에 `$ARGUMENTS`가 없음 ("입력 인자"로 풀어 씀) | `grep -F '$ARGUMENTS' SKILL.md` 결과 없음 |
| 18 | 필수 섹션이 모두 있고 일괄 생성 흔적 없음 | 섹션 제목 확인, 스킬끼리 같은 문장·같은 줄 수가 반복되지 않음 |

---

## Appendix B: 에이전트 품질 체크리스트

에이전트 생성/수정 시 아래 항목을 모두 확인:

| # | 항목 | 검증 방법 |
|---|------|----------|
| 1 | 위치가 `.kiro/agents/` 하위 | 디렉토리 경로 확인 |
| 2 | `name` 필드가 frontmatter에 존재 | `grep "^name:" {name}.md` |
| 3 | `name`이 파일명과 일치 | 파일명(확장자 제외) vs name 필드 비교 |
| 4 | `description`이 자동 위임 조건을 구체적으로 포함 | 트리거 상황이 명시되어 있는지 |
| 5 | `tools` 필드가 Kiro 선택자 배열로 존재 | `grep '^tools: \[' {name}.md` |
| 6 | `## 실행 시점` 섹션에 3개 이상 트리거 조건 | bullet 항목 수 확인 |
| 7 | `## 참조` 섹션이 테이블 형식 | `\| File \| Purpose \|` 패턴 존재 |
| 8 | 워크플로우가 5단계 구조 (분석→계획→실행→검증→보고) | 5개 단계 존재 확인 |
| 9 | `## 예외사항` 섹션에 2개 이상 항목 | "다음은 **문제가 아닙니다**" 패턴 |
| 10 | 본문에 자율 수행 지시사항이 충분히 포함 | 시스템 프롬프트로서 독립 동작 가능한지 |
| 11 | 마크다운 형식 오류 없음 | 닫히지 않은 코드 블록, 깨진 테이블 |
| 12 | Claude Code 전용 필드(`memory`, `background`, `isolation`, `maxTurns`, `skills`, `model: inherit`)가 없음 | `grep -E "^(memory\|background\|isolation\|maxTurns\|skills):" {name}.md` 결과 없음 |

---

## Appendix C: 스킬 vs 에이전트 선택 가이드

어떤 작업을 스킬로 만들지, 에이전트로 만들지 판단 기준:

| 기준 | 스킬 (`.kiro/skills/`) | 에이전트 (`.kiro/agents/`) |
|------|--------------------------|------------------------------|
| **실행 환경** | 메인 대화에 지식 주입 | 별도 컨텍스트에서 격리 실행 |
| **호출 방식** | description 매칭 자동 활성화 + `/skill-name` | description 매칭 자동 위임 + "X 에이전트로 ~해줘" 명시 요청 + 에이전트 선택기 |
| **자율성** | 낮음 — 정해진 워크플로우 실행 | 높음 — 스스로 판단하며 수행 |
| **실행 시간** | 짧음 (1~5분) | 길 수 있음 (5~30분) |
| **컨텍스트** | 메인 대화 컨텍스트 공유 | 독립 컨텍스트 (메인 오염 없음) |
| **메모리** | 세션 내에서만 유효 | 별도 메모리 기능 없음 — 파일(PROGRESS.md 등)이나 knowledgeBase로 보존 |
| **모델** | 부모 모델 고정 | `model` 필드로 지정 가능 (단계별 분담은 Phase 9 워크플로우 `modelId`가 확실) |
| **도구·권한** | 메인 세션 권한 그대로 | `tools`·`permissions`로 제한 가능 |
| **적합한 작업** | 검증, 빌드, 배포 체크리스트, 문서 생성 | 품질 감사, 패턴 탐지, 회귀 감지, 테스트 생성 |

---

## Appendix D: Kiro 고유 기능과의 관계

이 셋업은 Kiro의 기본 기능과 일부 겹친다. 겹치는 부분은 아래처럼 나눠 쓰는 것을 권장한다.

| Kiro 기능 | 이 셋업과의 관계 | 권장 사용법 |
|-----------|-----------------|------------|
| **Specs** (`.kiro/specs/{feature}/` — requirements → design → tasks) | `clarify-requirements` + PLAN.md와 역할이 겹침 | 여러 파일에 걸친 기능 개발은 Spec으로 진행하고 PLAN.md에는 `Spec: {feature}` 한 줄로 연결. `clarify-requirements`는 Spec 없이 처리하는 작은 작업의 게이트로 사용 |
| **Workflows** (`.kiro/workflows/`) | auto-work 루프·서브에이전트 위임과 역할이 겹침 | 단계마다 다른 모델·독립 컨텍스트가 필요한 큰 작업은 레시피(Phase 9)로, 작은 작업의 반복 처리는 auto-work로 |
| **Hooks** (`.kiro/hooks/`) | 셋업에는 없음 | 파일 저장 시 테스트 실행처럼 사람이 매번 요청하던 반복 동작이 있을 때만 추가 (선택) |
| **AGENTS.md** | steering의 대안 | 다른 AI 도구와 같은 규칙 파일을 공유해야 할 때 루트 `AGENTS.md` 사용. 항상 포함되며 inclusion 모드는 없음 |
| **Agent Skills 표준** | `.kiro/skills/`가 이 표준을 따름 | Claude Code와 병행하면 같은 SKILL.md를 `.claude/skills/`에도 둘 수 있다. 단 Kiro용은 `argument-hint`·`allowed-tools`·`$ARGUMENTS`를 쓰지 않는다 |
