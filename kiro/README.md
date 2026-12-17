# Kiro Project Setup Guide

> `KIRO_PROJECT_SETUP_PROMPT.md` 사용 설명서 (Kiro 버전, 저장소의 `kiro/` 폴더)
>
> Claude Code용 원본은 [`claude-code/`](../claude-code/), Codex판은 [`codex/`](../codex/)에 있습니다. 두 버전의 차이는 [FAQ: Claude Code 원본과 무엇이 다른가?](#q-claude-code-원본과-무엇이-다른가)를 참고하세요.

---

## 처음 쓰는 경우

이 순서만 따라가면 됩니다. 나머지 섹션은 필요할 때 찾아 읽으세요.

1. **가이드 받기**: 이 저장소를 셋업할 프로젝트 폴더 **밖**에 받습니다 ([3. 사전 준비](#3-사전-준비)). 프로젝트 안에 두면 AI가 이 가이드까지 프로젝트 파일로 분석합니다
2. **프로젝트 열기**: Kiro IDE에서 셋업할 프로젝트 폴더를 열고 새 세션을 시작합니다 (Plan·Spec 같은 워크플로우 에이전트는 고르지 않음)
3. **Prompt 1**: [5. 빠른 시작](#5-빠른-시작)의 Prompt 1을 채팅창에 붙여 넣고 `{…}` 자리를 채웁니다. AI가 프로젝트 유형과 추천 스킬 목록을 보여 주면 검토하고 승인합니다
4. **Prompt 2**: 같은 채팅에 Prompt 2를 붙여 넣습니다
5. **확인**: [셋업 확인](#셋업-확인) 표대로 점검한 뒤 `/status`로 첫 작업을 시작합니다

> 자동 작업 `/auto-work`는 AI가 파일을 직접 고칩니다. 처음에는 꼭 `/auto-work --max-tasks 1 --interactive`로 한 건씩 확인하며 실행하세요.

---

## 목차

1. [개요](#1-개요)
2. [장점 / 한계 / 기대효과](#2-장점--한계--기대효과)
3. [사전 준비](#3-사전-준비)
4. [셋업 방식 선택](#4-셋업-방식-선택)
5. [빠른 시작 (2 프롬프트)](#5-빠른-시작)
6. [단계별 가이드 (5 프롬프트)](#6-단계별-가이드)
7. [프로젝트 유형별 커스터마이징](#7-프로젝트-유형별-커스터마이징)
8. [셋업 후 일상 워크플로우](#8-셋업-후-일상-워크플로우)
9. [생성되는 파일 구조](#9-생성되는-파일-구조)
10. [트러블슈팅](#10-트러블슈팅)
11. [FAQ](#11-faq)
12. [사용 시 주의사항](#12-사용-시-주의사항)

---

## 1. 개요

### 이 가이드는 무엇인가

`KIRO_PROJECT_SETUP_PROMPT.md`는 **어떤 프로젝트에든** Kiro AI 에이전트 환경을 구축하는 범용 프롬프트 모음입니다. 이 프롬프트를 입력하면 AI가 자동으로:

- 프로젝트를 분석하여 **steering 파일**(`.kiro/steering/`, AI 지시사항) 생성
- **PLAN.md** / **PROGRESS.md** / **BACKLOG.md**로 작업 관리 체계 구축 (의존성 차단 작업은 BACKLOG로 분리, 완료 항목은 PROGRESS로 자동 이관)
- **USER_TASKS.md**로 사용자만 할 수 있는 일(발송·승인·로그인·회의·판정)을 AI 작업과 나눠 관리하고, 필요하면 **REQUESTS.md**로 다른 사람에게 받을 자료·회신을 관리
- **PROGRESS.md 월별 archive** (`.kiro/progress/YYYY-MM.md`)로 진행 기록이 비대해지지 않게 분할 보관
- 프로젝트에 맞는 **커스텀 스킬/에이전트** 설계 및 생성
- **자율 워크플로우**로 AI가 반복 작업을 자동 수행

### 누가 사용하는가

- Kiro를 처음 프로젝트에 도입하는 개발자
- AI 에이전트가 프로젝트 규칙을 지키며 작업하도록 세팅하고 싶은 개발자
- 반복 작업을 AI에게 위임하고 싶은 개발자

---

## 2. 장점 / 한계 / 기대효과

### 장점

| 항목 | 설명 |
|------|------|
| **범용성** | 웹, 백엔드, 모바일, 데이터, 인프라 등 어떤 프로젝트에든 동일한 프롬프트로 적용 가능 |
| **복사-붙여넣기 셋업** | 프롬프트 2~5개를 순서대로 입력하는 것만으로 AI 에이전트 환경이 완성됨 |
| **세션 간 연속성** | PLAN.md / PROGRESS.md / BACKLOG.md를 통해 AI가 이전 세션의 맥락과 차단 작업을 이어받음. 완료 항목은 PROGRESS로 자동 이관되어 PLAN은 항상 TODO만 유지 |
| **사람 일과 AI 일 분리** | USER_TASKS.md와 `/user-tasks`가 사용자 차례를 기한순(D-day)으로 보여 주고, 끝났다고 알리면 PROGRESS 기록과 풀린 AI 작업 제안까지 이어 줌. 에이전트는 발송·승인을 대신하지 않고 행으로 남김 |
| **요청·회신 추적** | (선택) REQUESTS.md + `/track-request`가 초안 저장·발송·회신·해소를 이벤트마다 관련 문서에 한 번에 반영하고, 검사 스크립트가 상태 값·기한 경과·발송 할 일 짝을 확인 |
| **진행 기록 분할 보관** | PROGRESS.md는 당월 entries만 유지하고, 이전 월은 `.kiro/progress/YYYY-MM.md`로 archive — 파일이 비대해지지 않음 |
| **스킬/에이전트 분리** | 정형 작업(스킬)과 자율 작업(에이전트)을 명확히 분리하여 예측 가능한 AI 활용 |
| **품질 기준 내장** | 스킬 생성 시 필수 섹션, PASS/FAIL 기준, 예외사항 등 품질 체크리스트가 강제됨 |
| **자기 유지보수** | manage-skills / verify-implementation 메타 스킬이 코드 변경을 분석해 스킬 갱신을 제안 (적용은 사용자 승인 후) |
| **점진적 도입** | 빠른 시작(2 프롬프트)으로 최소 셋업 후, 필요에 따라 스킬을 하나씩 추가 가능 |
| **요구사항 오정렬 방지** | 기본 포함 `clarify-requirements`(grilling) 스킬이 실행 전 수용 기준을 사용자와 정렬 — 잘못 이해한 채 작업하는 재작업을 차단 (mattpocock/skills 패턴) |
| **스킬 트리거 정밀도** | 적극적(pushy) description 작성 + should/should-NOT near-miss 트리거 검증으로, 의도한 상황에서만 정확히 발동 (revfactory/harness 패턴) |
| **피드백 기반 진화** | 피드백 유형→수정 대상 매핑 + agent-rules.md 변경 이력 테이블로, 스킬/에이전트가 사용할수록 개선되고 퇴행이 방지됨 (revfactory/harness 패턴) |
| **스킬 수정 안전장치** | 스킬 수정은 bounded edit(최소 diff, 1회 최대 3개) + 수정 게이트(개선/회귀 케이스 Before/After 점검) 통과 시에만 수용 — 수정이 누적돼도 스킬이 퇴행·비대화하지 않음 (microsoft/SkillOpt 패턴) |
| **세션 기록 기반 스킬 개선** | PROGRESS.md에 스킬 실행 결과(성공/실패/우회)를 남기고, manage-skills가 주기 점검 시 스캔하여 반복 실패 스킬을 개선 후보로 제안 — 승인 후에만 적용 (SkillOpt-Sleep 패턴) |
| **컨텍스트 경량화** | Progressive Disclosure(SKILL.md 500줄 이내, 세부는 references/ 분리)로 스킬이 많아져도 시스템 프롬프트 비대화를 억제 |
| **대형 코드베이스 이해** | 선택적 Graphify 연동으로 코드베이스를 지식 그래프(God 노드/커뮤니티)로 1회 매핑 → grep 반복 없이 구조 파악, 토큰 절감 |
| **피드백 루프 내장** | 기본 포함 `tdd`(테스트 선행)·`diagnose-bug`(근본원인) 스킬로 "동작하지 않는 코드"를 조기 차단 (코드 개발형 기준) |
| **분석·문서형 지원** | 코드를 고치지 않는 분석 작업은 분석 섹션 작성, 문서 근거 검증, 기준선 검사, 읽기 전용 검토 에이전트로 기본 세트를 바꿈 |

### 한계

| 항목 | 설명 |
|------|------|
| **Kiro 전용 구성** | steering(`.kiro/steering/`)과 에이전트(`.kiro/agents/`)는 Kiro 형식이라 다른 AI 도구는 인식하지 않음. 스킬은 Agent Skills 표준이라 이식 가능하지만, Claude Code 원본과는 frontmatter·`$ARGUMENTS` 처리가 다름 (Claude Code 버전은 `claude-code/` 폴더) |
| **초기 토큰 소비** | 전체 셋업에 50K~100K+ 토큰을 소비하며, 스킬이 많을수록 매 세션 시스템 프롬프트도 커짐 |
| **AI 생성물 편차** | 프로젝트 복잡도와 코드 품질에 따라 PLAN.md, 스킬의 정확도가 달라질 수 있음 |
| **수동 유지보수 필요** | 프로젝트 구조(폴더명, 파일 위치) 변경 시 스킬의 참조 경로를 직접 갱신해야 함 |
| **멀티 에이전트 충돌** | 병렬 세션·도구의 파일 잠금이 규칙 기반(PLAN.md의 `[~]` 표기)이라 완벽한 동시성 제어는 아님 |
| **자율 루프 리스크** | auto-work가 코드를 자율 수정하므로, 검토 없이 사용하면 의도하지 않은 변경이 남을 수 있음 |
| **Graphify 외부 의존** | 지식 그래프 연동은 별도 CLI(`uv tool install graphifyy` 또는 `pipx`) 설치 후 `graphify kiro install`이 필요한 **선택 기능** — 미설치 시 grep/read 기반으로 동작하며, 코드 변경 시 그래프가 stale해질 수 있고 문서·이미지 추출은 모델 토큰을 소비함 |

### 기대효과

| 항목 | 설명 |
|------|------|
| **컨텍스트 유지로 생산성 향상** | 매 세션마다 프로젝트를 설명할 필요 없이, AI가 steering + PLAN.md를 읽고 즉시 작업 가능 |
| **반복 작업 자동화** | 빌드, 테스트, 검증, 문서 생성 등 정형화된 작업을 스킬로 1회 정의 후 반복 호출 |
| **일관된 코드 품질** | 품질 기준이 스킬에 내장되어 있어, AI가 누가 실행하든 동일한 검증 기준을 적용 |
| **온보딩 비용 절감** | 새로운 팀원이 steering과 스킬 목록만 보면 프로젝트의 작업 방식과 규칙을 즉시 파악 |
| **기술 부채 가시화** | PLAN.md에 TODO가 우선순위별로 정리되어, 기술 부채와 개선 사항이 항상 가시적 |
| **AI 활용의 표준화** | 팀 내 AI 활용 방식이 스킬/에이전트로 표준화되어, 개인별 프롬프트 품질 편차를 줄임 |

---

## 3. 사전 준비

### 필수 조건

- [x] Kiro IDE 또는 Kiro CLI가 설치되어 있고 로그인되어 있음
- [x] 셋업할 프로젝트 폴더가 있음 (코드, 또는 분석할 자료와 업무 문서)

### 권장 조건

- [x] git이 초기화되어 있음 (`git init` 완료). Git이 아닌 다운로드본이면 상세 프롬프트 Phase 3·7의 대안을 씁니다
- [x] 패키지 매니저 설정 파일 존재 (`package.json`, `pyproject.toml`, `Cargo.toml` 등)
- [x] 테스트 프레임워크가 설정되어 있음 (pytest, jest, etc.). 분석·문서형이면 없어도 됩니다
- [x] 기존 업무 문서(작업 리스트, WBS, 회의록)가 있으면 경로를 알아 둡니다. Prompt 1에 넣습니다

### 이 가이드 받기

```bash
# 셋업할 프로젝트 폴더 밖에 받는다 (예: 홈 폴더)
git clone https://github.com/heejun8609/Agentic-Workflow-Project-setup.git ~/agentic-setup-guide
# Kiro판은 ~/agentic-setup-guide/kiro/ 에 있다
```

- 비공개 저장소이면 저장소 소유자에게 접근 권한을 받은 뒤 받습니다
- 이 가이드는 프롬프트를 복사해 오는 용도입니다. 프로젝트에 복사해 넣지 않습니다. 예외로 `templates/`의 파일은 안내에 따라 프로젝트 `.kiro/`로 복사합니다

### 시작 방법

- **Kiro IDE**
  1. File > Open Folder로 셋업할 프로젝트 폴더를 엽니다 (분석·문서형이고 저장소를 고치지 않으려면 저장소의 **상위 폴더**를 엽니다. 상세 프롬프트 Phase 3)
  2. 채팅 창의 새 세션 화면("Let's build")에서 워크플로우 에이전트(Spec, Plan, Bug Fix, Quick Spec)를 고르지 말고 채팅 입력창에 바로 프롬프트를 붙여 넣습니다. 기본(Default) 에이전트가 처리합니다
  3. Plan 에이전트는 읽기 전용이라 파일을 만들지 못합니다. 채팅 입력창 아래 막대의 에이전트 이름이 "Default"인지 확인하세요
- **Kiro CLI**:

```bash
cd /path/to/your/project
kiro-cli chat
```

---

## 4. 셋업 방식 선택

이 저장소는 **동일한 결과물**을 만드는 세 가지 방식을 제공합니다. 프로젝트 규모와 품질 요구에 따라 선택하세요.

| 방식 | 문서 | 프롬프트 수 | 소요 시간 | 특징 |
|------|------|-----------|----------|------|
| **빠른 시작** | README 섹션 5 | 2개 | 10~15분 | 최소한의 입력으로 빠르게 셋업. 소규모 프로젝트에 적합 |
| **단계별 가이드** | README 섹션 6 | 5개 | 20~30분 | 단계마다 결과를 확인하며 진행. AI 자체 검증 포함 |
| **상세 프롬프트** | `KIRO_PROJECT_SETUP_PROMPT.md` | 8개 (+선택 Phase 9) | 30~45분 | Phase별 전체 프롬프트 + 스킬/에이전트 템플릿 + 품질 체크리스트(Appendix A/B/C/D) 포함. 품질을 최대한 통제하고 싶을 때 사용 |

**선택 기준:**
- **"빨리 써보고 싶다"** → 빠른 시작 (섹션 5)
- **"결과를 확인하면서 진행하고 싶다"** → 단계별 가이드 (섹션 6)
- **"스킬 품질까지 정밀하게 통제하고 싶다"** → 상세 프롬프트 (`KIRO_PROJECT_SETUP_PROMPT.md`)

> **참고**: 빠른 시작/단계별 가이드는 상세 프롬프트의 **요약본**입니다. 상세 프롬프트에만 있는 내용: 스킬 YAML 템플릿, 에이전트 템플릿, Appendix A(스킬 품질 체크리스트 17항목), Appendix B(에이전트 품질 체크리스트 12항목), Appendix C(스킬 vs 에이전트 선택 가이드), Appendix D(Kiro 고유 기능과의 관계). AI 생성물의 품질이 기대에 못 미치면 상세 프롬프트의 해당 Phase를 직접 입력해보세요.

---

## 5. 빠른 시작

> 프롬프트 2개로 전체 셋업을 완료하는 방법

### Prompt 1: 기반 구축 + 스킬 설계

아래를 Kiro 채팅에 그대로 복사-붙여넣기하세요. 고칠 곳은 두 군데입니다.
- `{한 줄 설명}`: 프로젝트 목표 한 줄
- `{경로 — …}`: 기존 업무 문서 경로. 없으면 `## 기존 업무 문서` 절을 통째로 지웁니다

````
이 프로젝트에 Kiro AI 에이전트 환경을 구축해줘. 아래 단계를 순서대로 진행해:

## 프로젝트 목표
{한 줄 설명 — 예: "Next.js + Supabase 기반 할일 관리 앱", "Python FastAPI 백엔드 서비스", "Flutter 모바일 앱"}

## 기존 업무 문서 (있으면)
{경로 — 작업 리스트, WBS, 회의록, 이전 분석 결과. 없으면 이 절을 지운다}

## 단계

### 1. 프로젝트 분석 → steering 생성
기존 업무 문서가 있으면 코드보다 먼저 읽고, steering에는 내용을 복사하지 말고 경로와 역할만 적어.
프로젝트를 탐색하여 `.kiro/steering/`에 아래 4개 파일을 생성해 (모두 맨 위에 `inclusion: always` frontmatter):
- product.md: Project Overview, Core Concepts
- tech.md: Tech Stack, Running Commands, 이 PC에서 실제로 실행할 수 있는지 (언어 버전, 설정 파일, 자격 증명 유무)
- structure.md: Folder Structure
- agent-rules.md: AI Instructions (파일을 읽은 후 수정, 테스트 필수, 커밋 금지, 서브에이전트 최대 3개) + Custom Skills & Agents 섹션 (빈 테이블로)
  - 4번에서 분석·문서형으로 판단되면 "테스트 필수"를 이렇게 바꿔: 분석 대상은 고치지 않음, 실행하지 못한 확인은 PASS가 아니라 "미실행"과 이유로 적음, 근거는 파일 경로와 행 번호로 붙임

### 2. PLAN.md + PROGRESS.md + BACKLOG.md + USER_TASKS.md 생성
- PLAN.md: **지금 즉시 진행 가능한** TODO 체크리스트 (P0/P1/P2, [ ]/[~]/[!]). 상단에 BACKLOG.md 링크 + 완료 이력은 PROGRESS.md 참조 안내. **완료 항목은 PLAN.md에 남기지 않음 — 즉시 PROGRESS.md로 이관**. 기존 작업 리스트가 있으면 그 작업 ID·완료 기준을 그대로 쓰고 원본 경로를 상단에 적기. 발송·승인·설치처럼 사람이 할 일은 "초안 준비"까지만 PLAN에 두고, 항목마다 첫 하위 줄에 `- [사용자] H-NN` 또는 `- [사용자] 없음`
- PROGRESS.md: Active 테이블 + "이번 달 세션 요약" 섹션 (당월 entries만 유지). 상단에 archive 안내(`.kiro/progress/YYYY-MM.md`)
- BACKLOG.md: 외부 의존성 차단 작업 ([BL-NN] ID, Blocker / Unblock trigger / Owner / Linked PLAN section 메타 필수)
- USER_TASKS.md: 사용자만 할 수 있는 일(발송, 승인·결정, 자격 증명, 회의·자료, 외부 환경, 판정, 화면 확인)을 `H-NN` 행으로. 가이드 폴더의 `kiro/templates/USER_TASKS.md` 템플릿을 복사
- (다른 사람에게 자료·회신을 받는 프로젝트면) REQUESTS.md: 가이드 폴더의 `kiro/templates/REQUESTS.md` 템플릿을 복사
- agent-rules.md에 추가 규칙:
  - 세션 시작 시 세 파일 모두 읽기 + PROGRESS.md의 당월 이외 entries archive 후보 보고
  - BACKLOG의 Unblock trigger 점검, 차단되면 PLAN→BACKLOG 이동, 승격은 사용자 승인 필요
  - 작업 완료 시 PROGRESS.md 기록 후 PLAN.md에서 해당 줄 즉시 삭제 ([x]로 남기지 않음)
  - 사람 일은 대신하지 않고 USER_TASKS.md에 적기, 세션 시작 시 7일 안 기한 알리기

### 3. .gitignore에 PLAN.md, PROGRESS.md, BACKLOG.md, USER_TASKS.md, REQUESTS.md, .kiro/steering/, .kiro/skills/, .kiro/agents/, .kiro/progress/ 추가 (.kiro/ 전체는 제외하지 말 것 — .kiro/settings/ 등 다른 Kiro 설정까지 빠짐)
(단, 워크스페이스 루트가 Git 저장소가 아니면 — 예: 저장소의 상위 폴더를 열었거나 Git이 아닌 다운로드본이면 — .gitignore는 건드리지 말고 작업 파일을 워크스페이스 루트에 둬)

### 4. 스킬/에이전트 추천
먼저 프로젝트 유형을 근거와 함께 판단해:
- 코드 개발형(코드를 고치고 테스트로 검증): 정리 세트(cleanup-deadcode, cleanup-files, refactor-safe 스킬 + cleanup-auditor 에이전트)와 clarify-requirements, tdd, diagnose-bug를 기본으로 포함
- 분석·문서형(기존 코드·자료를 읽고 분석서·진단 보고서를 만들며, 분석 대상은 고치지 않음): 정리 세트·tdd는 빼고, clarify-requirements, diagnose-bug(수정 없는 정적판), cleanup-auditor(읽기 전용판)에 더해 분석 섹션 작성, 문서 근거 검증(인용한 파일·행 확인), 기준선 검사, 읽기 전용 검토 에이전트, 메시지 초안 스킬을 추천
- 혼합: 지금 단계 기준으로 고름
- 모든 유형: 사람 일 관리 세트(user-tasks, REQUESTS.md를 쓰면 track-request·draft-message)를 기본으로 포함
판단 결과와 근거를 먼저 보여 줘. 그다음 프로젝트에 필요한 Skills, Agents를 카테고리별로 추천해줘:
프로젝트관리 / 파이프라인 / 품질검증 / 분석진단 / 코드생성 / 문서릴리스 / 에이전트
각각 이름, 설명, 사용 상황, 워크플로우 3~5단계를 포함해서.

추천 결과를 보여주고 내 승인을 받은 뒤 다음 단계를 진행해.
````

> **AI가 스킬 추천 목록을 보여줍니다.** 목록을 검토하고 불필요한 것을 제거하거나 추가 요청하세요.
> 승인할 준비가 되면 다음 프롬프트를 입력합니다.

<details>
<summary>예시 결과 미리보기 (BMW ML 데이터셋 프로젝트)</summary>

**.kiro/steering/product.md — Project Overview (발췌)**
```
BMW 차량 진단 데이터를 활용한 ML 학습용 데이터셋 생성 파이프라인.
Tech Stack: Python 3.11, pandas, scikit-learn, pytest, DVC
```

**PLAN.md — P0 항목 (발췌)**
```
## P0 — Critical (이번 스프린트)
- [ ] 데이터 증강 모듈 구현 — SMOTE, 노이즈 주입 (src/augment/)
- [ ] 검증 모듈 구현 — 스키마 검증, 분포 검증 (src/validate/)
- [ ] 최종 데이터셋 50K 샘플 달성

> 의존성 대기 작업은 BACKLOG.md 참조
> 완료 이력은 PROGRESS.md(당월) 및 .kiro/progress/YYYY-MM.md(과거) 참조
```

**BACKLOG.md — 의존성 차단 작업 (발췌)**
```
### [BL-01] BMW 실차 데이터 정식 액세스
- Blocker: BMW IT 보안팀 API 키 발급 승인 대기
- Unblock trigger: 액세스 키 발급 완료 + VPN 설정 가이드 수령
- Owner: @morris
- Linked PLAN section: P0 (해소 시 즉시 승격)
```

**스킬 추천 목록 (예시)**

| 카테고리 | 이름 | 설명 |
|---------|------|------|
| 프로젝트관리 | `status` | 현황 대시보드 |
| 파이프라인 | `pipeline` | 전체 파이프라인 순차 실행 |
| 품질검증 | `validate-dataset` | 데이터셋 PASS/FAIL 검증 |
| 프로젝트관리 | `auto-work` | PLAN.md 기반 자율 작업 루프 |
| 메타 | `verify-implementation` | 통합 검증 오케스트레이터 |
| 메타 | `manage-skills` | 스킬 유지보수 |
| 메타 | `archive-progress` | PROGRESS.md 월별 분할 보관 |
| 정리 | `cleanup-deadcode` | 미사용 import·함수·도달불가 코드 정리 (기본 포함) |
| 정리 | `cleanup-files` | 고아 파일·빈 폴더·임시 파일 정리 (기본 포함) |
| 리팩토링 | `refactor-safe` | 동작 보존 소규모 리팩토링 (기본 포함) |
| 요구사항 | `clarify-requirements` | 실행 전 요구사항 정렬 (grilling, 기본 포함) |
| 품질검증 | `tdd` | 테스트 선행 Red-Green-Refactor (기본 포함) |
| 분석·진단 | `diagnose-bug` | 버그 근본원인 진단 (기본 포함) |
| 사람 일 | `user-tasks` | 사용자 할 일(USER_TASKS.md) 기한순 보기·완료·추가 (기본 포함) |
| 사람 일 | `track-request` | 요청·회신 이벤트 반영 (REQUESTS.md를 쓸 때) |
| 에이전트 | `quality-auditor` | 데이터셋 품질 종합 감사 |
| 에이전트 | `cleanup-auditor` | 죽은 코드·파일·기술부채 종합 감사 (기본 포함, 제안만) |

> 전체 예시: [`examples/bmw-ml-dataset/`](examples/bmw-ml-dataset/)
> 예시 폴더는 사람 일 관리 세트(USER_TASKS.md, `user-tasks`, `track-request`)를 넣기 전에 만들었습니다. 이 세트의 모양은 [`templates/`](templates/)를 보세요.

</details>

### Prompt 2: 스킬 생성 + 자동화

````
승인한 스킬들을 생성해줘.

스킬/에이전트 생성 규칙:
- 생성 전 기존 스킬/에이전트와 중복 검토 — 겹치면 신규 대신 기존 항목 확장(UPDATE)
- 스킬: .kiro/skills/{name}/SKILL.md (frontmatter: name, description만. argument-hint/allowed-tools는 쓰지 말고, 입력 인자 형식은 제목 아래 인용 블록에 적기. 본문에 $ARGUMENTS 대신 "입력 인자"라고 쓰기)
- 에이전트: .kiro/agents/{name}.md (frontmatter: name, description, tools 배열 예: ["read", "shell"]. 정리 감사 에이전트는 permissions로 삭제 계열 셸 명령 deny)
- description은 트리거 상황 + 후속 키워드(재실행/업데이트/수정)를 포함해 적극적(pushy)으로 작성
- 필수 섹션 순서: # 제목 → 도입부 → ## 실행 시점(3개+) → ## 참조(| File | Purpose | 테이블, ls 검증 실제경로만) → ## 워크플로우 → ## 결과 출력 → ## 예외사항(2개+)
- SKILL.md 본문 500줄 이내 — 초과분은 스킬 하위 references/로 분리 (Progressive Disclosure)
- 검증 스킬은 워크플로우에 PASS/FAIL 기준 포함

함께 생성:
- .kiro/steering/project-conventions.md (프로젝트 규칙)
- .kiro/steering/skill-cross-reference.md (스킬 인덱스)
- .kiro/steering/safe-cleanup-strategy.md (정리 안전 5단계 모델 + 면제 패턴)
- .kiro/steering/CONTEXT.md (도메인 용어·개념 사전 — 스킬/에이전트가 참조하여 일관된 용어로 소통)
- 위 레퍼런스 4개는 모두 맨 위에 `inclusion: manual` frontmatter를 넣어 항상 로드되지 않게 할 것 (채팅에서 #파일명으로 첨부)
- 메타 스킬 3개: verify-implementation (통합 검증), manage-skills (스킬 유지보수 — 수정은 bounded edit + 개선/회귀 케이스 수정 게이트 통과 시에만 수용, 주기 점검 시 PROGRESS.md 스킬 실행 결과 스캔), archive-progress (PROGRESS.md 월별 archive)
- auto-work 스킬 (PLAN.md 자율 루프, --max-tasks N) — 작업 실행 전 clarify-requirements 게이트 + graphify query 이해 단계 포함, 완료 시 PROGRESS.md 기록(사용 스킬·실행 결과 포함) + PLAN.md 항목 삭제까지 자동 처리
- 코드 개발형이면 기본 포함 정리 세트: cleanup-deadcode, cleanup-files, refactor-safe 스킬 + cleanup-auditor 에이전트 (모두 safe-cleanup-strategy.md의 5단계 모델 준수 — 자동 삭제 금지, 사용자 승인 후 제거·검증)
- 코드 개발형이면 기본 포함 엔지니어링 워크플로우 세트: clarify-requirements (실행 전 요구사항 정렬), tdd (테스트 선행), diagnose-bug (버그 근본원인 진단)
- 모든 유형에 기본 포함 사람 일 관리 세트: user-tasks (사용자 할 일 보기·완료·추가·검사). REQUESTS.md를 쓰면 track-request (요청·회신 이벤트 반영), draft-message (맥락 점검표가 있는 메시지 초안)도. SKILL.md와 검사 스크립트는 가이드 폴더의 `kiro/templates/skills/`에서 복사하고 `{…}` 자리를 바꿈
- 분석·문서형이면 정리 세트와 tdd는 만들지 말고, 앞에서 승인한 대체 세트를 만들기 (clarify-requirements는 그대로, diagnose-bug는 수정 없는 정적판, cleanup-auditor는 읽기 전용판, safe-cleanup-strategy.md는 탐지·분류·보고 3단계만)

완료 후 .kiro/steering/agent-rules.md의 Skills 섹션에 전체 스킬 목록 테이블 추가해줘.
````

> **완료!** 아래 [셋업 확인](#셋업-확인)으로 결과를 점검하세요. 그다음 `/status`로 현황을 보고, 자동 작업은 `/auto-work --max-tasks 1 --interactive`로 한 건씩 확인하며 시작합니다.

<details>
<summary>예시 결과 미리보기 (BMW ML 데이터셋 프로젝트)</summary>

**validate-dataset 스킬 frontmatter**
```yaml
name: validate-dataset
description: 데이터셋 품질을 검증합니다 — 스키마, 분포, 중복, 슬롯 커버리지를 점검하고 PASS/FAIL 판정합니다.
```

본문 제목 아래 (Claude Code의 `argument-hint`·`allowed-tools` 대신):

```markdown
> **입력 인자**: `/validate-dataset` 뒤에 `[선택사항: --stage raw|processed|final]` 형식으로 입력 (생략 시 기본값)
> **도구 범위**: 파일을 직접 편집하지 않음 (읽기와 명령 실행만)
```

**agent-rules.md — Skills 테이블 (발췌)**

| Skill | 설명 | 사용 상황 |
|-------|------|----------|
| `/validate-dataset` | 데이터셋 품질 검증 | 파이프라인 실행 후, PR 생성 전 |
| `/pipeline` | 전체 파이프라인 순차 실행 | 데이터 갱신이 필요할 때 |
| `/status` | 프로젝트 현황 대시보드 | 세션 시작 시 |
| `/auto-work` | PLAN.md 기반 자율 작업 루프 | 반복 작업 자동화 시 |
| `/verify-implementation` | 전체 검증 스킬 통합 실행 | 기능 구현 완료 후 |
| `/manage-skills` | 스킬 유지보수 및 갱신 | 코드 구조 변경 후 |
| `/cleanup-deadcode` | 미사용 코드 안전 정리 (5단계 모델) | 기능 구현 완료 후, PR 생성 전 |
| `/cleanup-files` | 고아 파일·빈 폴더 안전 정리 | 구조 재구성 후, PR 생성 전 |
| `/refactor-safe` | 동작 보존 소규모 리팩토링 | 중복 추출·네이밍·함수 분리 시 |

> 전체 예시: [`examples/bmw-ml-dataset/`](examples/bmw-ml-dataset/)

</details>

### 셋업 확인

| 확인 | 방법 | 정상이면 |
|------|------|---------|
| steering | 왼쪽 활동 막대의 Kiro 아이콘 > Agent Steering & Skills | product, tech, structure, agent-rules(always)와 참조 문서 4개(manual)가 보임 |
| 스킬 | 채팅 입력창에 `/` 입력 | 만든 스킬 이름이 슬래시 명령 목록에 보임 |
| 에이전트 | 채팅 입력창 아래 막대의 에이전트 이름 클릭 | WORKSPACE 아래에 만든 에이전트가 보임 |
| 작업 파일 | 프로젝트 루트에서 `ls PLAN.md PROGRESS.md BACKLOG.md USER_TASKS.md .kiro/steering .kiro/skills` | 파일과 폴더가 모두 있음 |
| 사람 일 연결 | `python3 .kiro/skills/user-tasks/scripts/user_tasks.py check` (REQUESTS.md를 쓰면 `--requests REQUESTS.md`) | 판정 PASS (FAIL 0) |
| 첫 실행 | `/status` | PLAN·BACKLOG 집계와 다음 권장 작업이 나옴 |
| 생성물 검토 | `structure.md`의 폴더 구조, `PLAN.md`의 항목, 스킬 `## 참조` 경로를 직접 읽어 봄 | 실제 프로젝트와 맞음 ([12. 사용 시 주의사항](#12-사용-시-주의사항)) |

하나라도 안 되면 [10. 트러블슈팅](#10-트러블슈팅)을 봅니다.

---

## 6. 단계별 가이드

> 각 단계의 결과를 확인하며 세밀하게 진행하는 방법

모든 프롬프트는 같은 채팅 세션에 차례로 붙여 넣습니다. Prompt 1의 `{경로}` 자리에는 기존 업무 문서 경로를 넣고, 없으면 그 줄을 지웁니다. 마지막에 위의 [셋업 확인](#셋업-확인)을 합니다.

### Prompt 1: 기반 구축 (Phase 1~3)

````
이 프로젝트를 분석하여 AI 에이전트 작업 환경을 구축해줘:

0. (있으면) 기존 업무 문서 먼저 읽기: {경로 — 작업 리스트, WBS, 회의록. 없으면 이 줄을 지운다}. steering에는 내용을 복사하지 말고 경로와 역할만
1. `.kiro/steering/`에 steering 4개 생성 (모두 `inclusion: always`) — product.md(Project Overview, Core Concepts), tech.md(Tech Stack, Running Commands, 이 PC의 실행 가능 여부), structure.md(Folder Structure), agent-rules.md(AI Instructions)
2. PLAN.md 생성 — **지금 즉시 진행 가능한** 개선 TODO 체크리스트 (P0/P1/P2 우선순위, [ ]/[~]/[!] 상태 — **[x]는 사용하지 않음, 완료 시 PROGRESS.md로 즉시 이관**). 상단에 BACKLOG.md 링크 + 완료 이력은 PROGRESS.md 참조 안내. 기존 작업 리스트가 있으면 그 ID·완료 기준을 그대로 쓰기
3. PROGRESS.md 생성 — Active 작업 테이블 + "이번 달 세션 요약" 섹션 (당월 entries만 유지). 상단에 archive 안내(`.kiro/progress/YYYY-MM.md`)
4. BACKLOG.md 생성 — 외부 의존성 차단 작업을 [BL-NN] ID로 분리. 각 항목에 Blocker / Unblock trigger / Owner / Linked PLAN section 메타 명시
4-1. USER_TASKS.md 생성 — 사용자만 할 수 있는 일을 `H-NN` 행으로 (가이드 폴더의 `kiro/templates/USER_TASKS.md` 복사). PLAN 항목마다 첫 하위 줄 `- [사용자] H-NN` 또는 `- [사용자] 없음`. 다른 사람에게 자료·회신을 받는 프로젝트면 REQUESTS.md도 (`kiro/templates/REQUESTS.md`)
5. .gitignore에 PLAN.md, PROGRESS.md, BACKLOG.md, USER_TASKS.md, REQUESTS.md, .kiro/steering/, .kiro/skills/, .kiro/agents/, .kiro/progress/ 추가 (.kiro/ 전체는 제외하지 않음). 단, 워크스페이스 루트가 Git 저장소가 아니면(저장소의 상위 폴더를 열었거나 Git이 아닌 다운로드본) .gitignore는 건드리지 말고 작업 파일을 워크스페이스 루트에 둠
6. agent-rules.md에 세션 시작 규칙 추가:
   - 세 파일(PLAN/PROGRESS/BACKLOG) 먼저 읽기
   - PROGRESS.md의 당월 이외 entries는 archive 후보로 보고 (자동 이동 금지)
   - BACKLOG의 Unblock trigger 점검, 차단되면 PLAN→BACKLOG 이동, 승격은 사용자 승인 후에만
   - 작업 완료 시 PROGRESS.md 기록 후 PLAN.md에서 해당 줄 즉시 삭제 ([x] 사용 금지)
   - 멀티에이전트 잠금 규칙
   - 사람 일은 대신하지 않고 USER_TASKS.md에 행으로 적기, 세션 시작 시 7일 안 기한 알리기

완료 후 아래 항목을 자체 검증하고, 문제가 있으면 수정해:
- structure.md에 프로젝트 구조가 정확히 반영되었는가
- PLAN.md의 TODO 항목들이 실제로 의미 있는 개선사항이며 모두 즉시 진행 가능한가 (의존성 차단 항목은 BACKLOG로 이동되었는가, 완료 항목 [x]는 PLAN.md에 남아있지 않은가)
- PROGRESS.md에 archive 안내(.kiro/progress/)가 명시되었는가
- BACKLOG.md의 모든 항목에 Blocker / Unblock trigger / Owner / Linked PLAN section이 빠짐없이 기재되었는가
- PLAN 항목마다 `[사용자]` 첫 하위 줄이 있고, 적힌 번호가 USER_TASKS.md에 있는가
- .gitignore에 9개 패턴(PLAN.md, PROGRESS.md, BACKLOG.md, USER_TASKS.md, REQUESTS.md, .kiro/steering/, .kiro/skills/, .kiro/agents/, .kiro/progress/)이 추가되었는가 (워크스페이스 루트가 Git이 아니면 건너뜀)
````

<details>
<summary>예시 결과 미리보기 (BMW ML 데이터셋 프로젝트)</summary>

**.kiro/steering/product.md — Project Overview (발췌)**
```
BMW 차량 진단 데이터를 활용한 ML 학습용 데이터셋 생성 파이프라인.
Tech Stack: Python 3.11, pandas, scikit-learn, pytest, DVC
```

**PLAN.md — P0 항목 (발췌)**
```
## P0 — Critical (이번 스프린트)
- [ ] 데이터 증강 모듈 구현 — SMOTE, 노이즈 주입 (src/augment/)
- [ ] 최종 데이터셋 50K 샘플 달성

> 의존성 대기 작업: BACKLOG.md 참조
> 완료 이력: PROGRESS.md (당월) / .kiro/progress/YYYY-MM.md (과거)
```

**BACKLOG.md — 항목 (발췌)**
```
### [BL-01] BMW 실차 데이터 정식 액세스
- Blocker: BMW IT 보안팀 API 키 발급 승인 대기
- Unblock trigger: 액세스 키 발급 + VPN 설정 가이드 수령
- Owner: @morris
- Linked PLAN section: P0
```

**PROGRESS.md — 헤더 (발췌)**
```
## 진행 중인 작업 (Active)
| ID | 작업 | 담당 | 시작 시간 |
|----|------|------|----------|
| — | 현재 활성 작업 없음 | — | — |
```

> 전체 예시: [`examples/bmw-ml-dataset/.kiro/steering/`](examples/bmw-ml-dataset/.kiro/steering/), [`PLAN.md`](examples/bmw-ml-dataset/PLAN.md), [`PROGRESS.md`](examples/bmw-ml-dataset/PROGRESS.md), [`BACKLOG.md`](examples/bmw-ml-dataset/BACKLOG.md), [`.kiro/progress/2025-03.md`](examples/bmw-ml-dataset/.kiro/progress/2025-03.md)

</details>

### Prompt 2: 스킬 설계 (Phase 4)

````
먼저 프로젝트 유형을 근거와 함께 판단하고, 유형에 맞는 기본 세트로 추천해줘:
- 코드 개발형(코드를 고치고 테스트로 검증): 정리 세트(cleanup-deadcode, cleanup-files, refactor-safe, cleanup-auditor) + clarify-requirements, tdd, diagnose-bug
- 분석·문서형(기존 코드·자료를 읽고 분석서·진단 보고서를 만들며, 분석 대상은 고치지 않음): 정리 세트·tdd 제외. clarify-requirements, diagnose-bug(수정 없는 정적판), cleanup-auditor(읽기 전용판)에 더해 분석 섹션 작성, 문서 근거 검증(인용한 파일·행 확인), 기준선 검사, 읽기 전용 검토 에이전트, 메시지 초안 스킬
- 혼합: 지금 단계 기준으로 고름
- 모든 유형: 사람 일 관리 세트(user-tasks, REQUESTS.md를 쓰면 track-request·draft-message)
분석·문서형으로 판단되면 agent-rules.md의 "테스트 필수" 규칙을 "분석 대상은 고치지 않음, 실행하지 못한 확인은 '미실행'과 이유로 적음, 근거는 파일 경로와 행 번호"로 바꿔.
이 프로젝트에 필요한 Skills과 Agents를 추천해줘.
카테고리: 프로젝트관리 / 파이프라인 / 품질검증 / 분석진단 / 코드생성 / 문서릴리스 / 에이전트
각각 이름(kebab-case), 한 줄 설명, 사용 상황, 워크플로우(3~5단계)를 포함해.
실제로 자주 쓸 것만 선별하고, 너무 많이 만들지 마.
에이전트가 2개 이상 협업해야 하면 팀 아키텍처 패턴(파이프라인/팬아웃-팬인/생성-검증/감독자 등)을 먼저 제안해.

추천 결과를 보여준 뒤, 아래 기준으로 자체 점검하고 내 승인을 받아:
- 스킬 개수가 적절한가 (10~20개 권장, 30개 이상은 과도)
- 각 스킬의 용도가 명확하고 겹치지 않는가
- 에이전트가 정말 자율 수행이 필요한 작업인가
````

<details>
<summary>예시 결과 미리보기 (BMW ML 데이터셋 프로젝트)</summary>

**스킬 추천 테이블**

| 카테고리 | 이름 | 설명 | 워크플로우 |
|---------|------|------|----------|
| 프로젝트관리 | `status` | 현황 대시보드 | PLAN.md 파싱 → 데이터셋 확인 → 대시보드 출력 |
| 파이프라인 | `pipeline` | 전체 파이프라인 실행 | collect → preprocess → augment → validate |
| 품질검증 | `validate-dataset` | 데이터셋 검증 | 스키마 → 분포 → 중복 → 커버리지 |
| 프로젝트관리 | `auto-work` | 자율 작업 루프 | 작업 선택 → 실행 → 검증 → 기록 → 반복 |
| 메타 | `verify-implementation` | 통합 검증 | verify-* 스킬 순차 실행 → PASS/FAIL |
| 메타 | `manage-skills` | 스킬 유지보수 | git diff → 커버리지 매핑 → UPDATE/CREATE |
| 정리 | `cleanup-deadcode` | 미사용 코드 정리 | 탐지 → 등급분류 → 승인 → 제거+테스트 → 보고 |
| 정리 | `cleanup-files` | 고아 파일·빈 폴더 정리 | 탐지 → 등급분류 → 승인 → 제거+빌드 → 보고 |
| 리팩토링 | `refactor-safe` | 동작 보존 리팩토링 | 기준테스트 → 계획 → 소단위적용 → 동등검증 |
| 요구사항 | `clarify-requirements` | 실행 전 요구사항 정렬 | 모호점 식별 → 질문 → 수용 기준 확정 |
| 품질검증 | `tdd` | 테스트 선행 | 실패 테스트(Red) → 최소 구현(Green) → 리팩토링 |
| 분석·진단 | `diagnose-bug` | 버그 근본원인 진단 | 재현 → 가설 → graphify로 구조 파악 → 격리 → 최소 수정 |

**에이전트 추천**

| 이름 | 설명 | 자동 위임 조건 |
|------|------|--------------|
| `quality-auditor` | 데이터셋 품질 종합 감사 | 데이터 품질 질문, 파이프라인 실행 후 |
| `cleanup-auditor` | 죽은 코드·파일·기술부채 종합 감사 (제안만) | 정리/리팩토링/죽은 코드 질문, PR 생성 전 |

> 전체 예시: [`examples/bmw-ml-dataset/.kiro/`](examples/bmw-ml-dataset/.kiro/)

</details>

### Prompt 3: 스킬/에이전트 생성 (Phase 5~6)

````
승인한 스킬과 에이전트를 생성해줘. 아래 품질 기준을 반드시 지켜:

생성 전 중복 검토: 기존 스킬/에이전트와 역할이 겹치면 신규 생성 대신 기존 항목 확장(UPDATE)을 제안해.

스킬 (.kiro/skills/{name}/SKILL.md):
- YAML frontmatter: name(디렉토리명 일치), description만 (argument-hint, allowed-tools 금지 — 입력 인자 형식은 제목 아래 인용 블록에, 본문에 $ARGUMENTS 대신 "입력 인자")
- description은 트리거 상황 + 후속 키워드(재실행/업데이트/수정)를 포함해 적극적(pushy)으로 작성
- 필수 섹션: # 제목 → 도입부 → ## 실행 시점(3개+) → ## 참조 → ## 워크플로우 → ## 결과 출력 → ## 예외사항(2개+)
- SKILL.md 본문 500줄 이내 — 초과분은 스킬 하위 references/로 분리

에이전트 (.kiro/agents/{name}.md):
- YAML frontmatter: name, description(자동 위임 조건 포함), tools(배열, 예: ["read", "shell"])
- Claude Code 전용 필드(memory, background, isolation, maxTurns, skills, model: inherit) 금지
- 워크플로우 5단계: 분석→계획→실행→검증→보고

검증 스킬: 워크플로우에 PASS/FAIL 기준 필수

레퍼런스도 함께 생성:
- .kiro/steering/project-conventions.md
- .kiro/steering/skill-cross-reference.md
- .kiro/steering/safe-cleanup-strategy.md (정리 안전 5단계 모델 + 신뢰도 등급 + 면제 패턴)
- .kiro/steering/CONTEXT.md (도메인 용어·개념 사전)
- 위 레퍼런스 4개는 모두 맨 위에 `inclusion: manual` frontmatter (항상 로드되지 않게)

코드 개발형이면 기본 포함 정리 세트도 함께 생성:
- cleanup-deadcode, cleanup-files, refactor-safe 스킬 + cleanup-auditor 에이전트
- 모두 safe-cleanup-strategy.md의 5단계 모델 준수 (자동 삭제 금지, 승인 후 제거·검증)

코드 개발형이면 기본 포함 엔지니어링 워크플로우 세트도 함께 생성:
- clarify-requirements (실행 전 요구사항 정렬/grilling), tdd (테스트 선행), diagnose-bug (버그 근본원인 진단)
- 세 스킬 모두 CONTEXT.md를 참조하여 프로젝트 용어로 소통

분석·문서형이면 정리 세트와 tdd 대신 Prompt 2에서 승인한 대체 세트를 생성:
- clarify-requirements는 그대로, diagnose-bug는 수정 없는 정적판, cleanup-auditor는 읽기 전용판
- safe-cleanup-strategy.md는 탐지·분류·보고 3단계만 쓰는 읽기 전용판

기본 포함 사람 일 관리 세트도 함께 생성 (모든 프로젝트 공통):
- user-tasks (사용자 할 일 보기·완료·추가·`--check`). REQUESTS.md를 쓰면 track-request, draft-message도
- SKILL.md와 검사 스크립트(`user_tasks.py`, `check_requests.py`)는 가이드 폴더의 `kiro/templates/skills/`에서 `.kiro/skills/`로 복사하고 `{…}` 자리를 바꿈

완료 후 .kiro/steering/agent-rules.md에 스킬/에이전트 목록 테이블 추가.

생성 완료 후 아래 항목을 자체 검증하고, 문제가 있으면 수정해:
- 모든 스킬에 name 필드가 있고 디렉토리명과 일치하는가
- ## 참조 테이블의 파일 경로가 실제 존재하는가 (ls로 확인)
- ## 예외사항이 현실적인 케이스인가
````

<details>
<summary>예시 결과 미리보기 (BMW ML 데이터셋 프로젝트)</summary>

**validate-dataset — Step 1 PASS/FAIL 패턴 (발췌)**
```markdown
### Step 1: 스키마 검증
- **PASS**: 모든 컬럼이 스키마와 일치하고 필수 필드에 null이 0%
- **FAIL**: 컬럼 누락, 타입 불일치, 또는 필수 필드 null > 0%
```

**agent-rules.md — Skills 테이블 (자동 생성됨)**

| Skill | 설명 | 사용 상황 |
|-------|------|----------|
| `/validate-dataset` | 데이터셋 품질 검증 | 파이프라인 실행 후, PR 생성 전 |
| `/pipeline` | 전체 파이프라인 순차 실행 | 데이터 갱신이 필요할 때 |
| `/status` | 프로젝트 현황 대시보드 | 세션 시작 시 |
| `/auto-work` | PLAN.md 기반 자율 작업 루프 | 반복 작업 자동화 시 |

> 전체 예시: [`validate-dataset/SKILL.md`](examples/bmw-ml-dataset/.kiro/skills/validate-dataset/SKILL.md)

</details>

### Prompt 4: 메타 스킬 (Phase 7)

````
스킬 시스템의 자기 유지보수를 위한 메타 스킬 3개를 생성해줘:

1. verify-implementation — 모든 verify-* 스킬을 순차 실행, PASS/FAIL 판정, 이슈 수정 제안, 재검증
2. manage-skills — git 변경사항 분석 → 스킬 커버리지 매핑 → UPDATE/CREATE 제안(CREATE 전 중복 검토) → 품질 기준 강제
   - description 변경 시 트리거 검증: should-trigger / should-NOT-trigger(near-miss) 쿼리 각 3개 이상 점검
   - 본문 수정은 bounded edit(add/delete/replace 최소 diff, 1회 스킬당 최대 3개)로 제한하고,
     개선 케이스(1개+) + 회귀 케이스(2개+) Before/After 점검을 통과한 수정만 수용 (SkillOpt 수정 게이트)
   - 주기 점검 시 PROGRESS.md의 스킬 실행 결과(성공/실패/우회)를 스캔해 반복 실패·우회 스킬을 개선 후보로 제안 (승인 후 적용)
   - 피드백 반영 시 유형별 수정 대상 매핑(결과물 품질→스킬 기준, 트리거 누락→description 등) 후
     agent-rules.md 변경 이력 테이블(| 날짜 | 변경 내용 | 대상 | 사유 |)에 기록
3. archive-progress — PROGRESS.md에서 당월 이외 entries를 추출해 `.kiro/progress/YYYY-MM.md`로 이동
   - 이동 대상은 사용자 승인 후 실행 (자동 이동 금지)
   - 옵션: --dry-run (보고만), --month YYYY-MM (특정 월 강제)

동일한 스킬 품질 기준(frontmatter, 실행 시점, 참조 테이블, 예외사항)을 적용해.
````

<details>
<summary>예시 결과 미리보기 (BMW ML 데이터셋 프로젝트)</summary>

**verify-implementation 결과 (발췌)**
```markdown
## 통합 검증 결과
| 스킬 | 결과 | 상세 |
|------|------|------|
| validate-dataset | ✅ PASS | 스키마, 분포, 중복, 커버리지 모두 통과 |

종합: 1/1 스킬 PASS — 모든 검증 통과 ✅
```

**manage-skills 결과 (발췌)**
```markdown
## 스킬 유지보수 결과
| 스킬 | 상태 | 조치 |
|------|------|------|
| validate-dataset | ✅ 최신 | 변경 없음 |
| pipeline | ⚠️ UPDATE | 참조 경로 1건 수정 |
| augment-impact | 🆕 CREATE | 신규 생성 권장 |
```

> 전체 예시: [`verify-implementation/SKILL.md`](examples/bmw-ml-dataset/.kiro/skills/verify-implementation/SKILL.md), [`manage-skills/SKILL.md`](examples/bmw-ml-dataset/.kiro/skills/manage-skills/SKILL.md)

</details>

### Prompt 5: 자율 워크플로우 (Phase 8)

````
auto-work 스킬을 생성해줘:
PLAN.md에서 작업 선택 → 실행 → 검증 → 기록 → 반복
- 작업 완료 시: PROGRESS.md에 세션 entry 추가 + PLAN.md에서 해당 줄 즉시 삭제 ([x] 사용 금지)
- 세션 시작 시 PROGRESS.md의 당월 이외 entries archive 후보 보고
- PLAN 항목의 `[사용자]` 줄에 번호가 있으면 그 사용자 일은 하지 않고 건너뜀. 작업 중 사람 일이 생기면 USER_TASKS.md에 행 추가
안전장치: --max-tasks N(기본 3), 실패 시 [!] 표시, 서브에이전트 최대 3개

생성 후 한 건만 확인하며 실행해줘:
/auto-work --max-tasks 1 --interactive
````

<details>
<summary>예시 결과 미리보기 (BMW ML 데이터셋 프로젝트)</summary>

**auto-work 워크플로우 요약**
```
PLAN.md 읽기 → P0 미완료 작업 선택 → 실행 → pytest 검증 → 기록 → 반복

안전장치:
  --max-tasks N (기본 3) — N개 작업 후 자동 중지
  실패 시 [!] 표시하고 다음 작업으로 이동
  서브 에이전트 최대 3개 병렬 제한
```

**auto-work 실행 결과 (예시)**

| # | 작업 | 결과 | 소요 시간 |
|---|------|------|----------|
| 1 | 데이터 증강 모듈 구현 | ✅ 완료 | 8m |
| 2 | 검증 모듈 구현 | ✅ 완료 | 6m |
| 3 | 테스트 커버리지 80% | ⚠️ 실패 (68%) | 5m |

> 전체 예시: [`auto-work/SKILL.md`](examples/bmw-ml-dataset/.kiro/skills/auto-work/SKILL.md)

</details>

---

## 7. 프로젝트 유형별 커스터마이징

### Prompt 1의 `{한 줄 설명}` 예시

프로젝트 유형에 따라 이 부분만 바꾸면 AI가 자동으로 적절한 스킬을 추천합니다:

| 프로젝트 유형 | 한 줄 설명 예시 | AI가 자동 추천하는 스킬 예시 |
|-------------|---------------|--------------------------|
| **웹 프론트엔드** | "Next.js 14 + TypeScript 이커머스 플랫폼" | lint-check, build, component-gen, a11y-audit |
| **백엔드 API** | "FastAPI + PostgreSQL REST API 서비스" | api-test, db-migrate, endpoint-gen, load-test |
| **모바일 앱** | "Flutter 크로스플랫폼 헬스케어 앱" | build-ios, build-android, widget-gen, ui-test |
| **데이터 파이프라인** | "Python 기반 ML 학습 데이터 생성 파이프라인" | pipeline, validate, augment-impact, data-diff |
| **인프라/DevOps** | "Terraform + Kubernetes 인프라 관리" | plan-infra, apply-check, drift-detect, cost-audit |
| **라이브러리** | "TypeScript 유틸리티 라이브러리 (npm 패키지)" | test, lint, build, publish, api-doc-gen |
| **모노레포** | "Turborepo 기반 풀스택 모노레포 (앱 3개 + 공유 패키지)" | workspace-check, dep-graph, affected-test |
| **분석·문서형** | "인수인계받은 배치 코드 분석서 작성 (코드 수정 없음)" | code-analysis-section, verify-analysis-doc, verify-baseline-integrity, draft-message + 읽기 전용 검토 에이전트 (정리 세트·tdd 제외) |

> **분석·문서형**은 기존 코드·자료를 읽고 분석서·대응표·진단 보고서를 만드는 작업입니다. 상세 프롬프트에서 Phase 1(기존 업무 문서 입력), Phase 3(작업 파일을 저장소 밖에 두기), Phase 4(유형별 대체 세트), Phase 7(기준선 검사), Phase 9(문서 검토형 레시피)와 [`templates/`](templates/)를 함께 보세요.

### 추가 지시 예시

스킬 설계(Prompt 2) 단계에서 프로젝트 특성에 맞는 추가 지시를 붙일 수 있습니다:

```
# 테스트 중심 프로젝트라면:
추가로 테스트 관련 스킬을 강화해줘: test-coverage, mutation-test, snapshot-update

# 보안이 중요한 프로젝트라면:
보안 검증 에이전트를 반드시 포함해줘: dependency-audit, secret-scan, owasp-check

# 문서화가 중요한 프로젝트라면:
문서 관련 스킬을 추가해줘: api-doc-gen, storybook-update, changelog-gen
```

---

## 8. 셋업 후 일상 워크플로우

### 세션 시작 시

```bash
kiro-cli chat             # CLI 기준. IDE는 프로젝트 폴더를 열고 새 채팅 시작
```

`inclusion: always` steering(product/tech/structure/agent-rules)이 모든 대화에 자동 포함됩니다.

AI가 자동으로 PLAN.md, PROGRESS.md, BACKLOG.md를 읽고 현재 상태(+ BACKLOG의 Unblock trigger 점검 결과)를 보고합니다. USER_TASKS.md의 7일 안 기한(내가 할 일)도 함께 알려 줍니다.

### 자주 쓰는 명령

셋업이 기본으로 만드는 스킬입니다. 채팅 입력창에 `/`를 치면 목록이 나옵니다.

```
/status                                  # 현재 상태 + 다음 작업 확인
/user-tasks                              # 내가 할 일을 기한순으로 (끝나면 "H-03 완료: …")
/track-request M1 발송 12/18             # (REQUESTS.md를 쓰면) 보냈다·회신 왔다를 관련 문서에 한 번에 반영
/auto-work --max-tasks 1 --interactive   # 처음에는 한 건씩 확인하며 자동 작업
/auto-work --max-tasks 3                 # 익숙해진 뒤 3건까지 연속
/clarify-requirements {작업 설명}         # 작업 범위·완료 기준이 모호할 때
/verify-implementation                   # 검증 스킬(verify-*) 전부 실행
```

프로젝트에 맞춰 추가로 만든 스킬(예: 데이터 프로젝트의 `/validate-dataset`, `/pipeline`)도 같은 방식으로 실행합니다. 슬래시 명령 뒤에 쓴 텍스트는 스킬에 추가 지시로 전달됩니다.

### 세션 종료 시

세션 종료 전용 스킬은 기본으로 만들지 않습니다. agent-rules.md 규칙에 따라 작업이 끝날 때마다 PROGRESS.md 기록과 PLAN.md 정리가 이루어집니다. 마지막에 아래처럼 요청해 빠진 기록이 없는지 확인합니다.

```
오늘 한 작업이 PROGRESS.md에 모두 기록됐는지 확인하고, 끝난 PLAN.md 항목을 정리해줘
```

자주 쓰게 되면 `/manage-skills`로 세션 종료 스킬(예: `wrap-up`) 추가를 요청하세요.

### 코드 변경 후 스킬 유지보수

```
/manage-skills            # 변경된 파일 분석 → 스킬 업데이트/생성 제안
/verify-implementation    # 전체 검증 스킬 실행 → 이슈 수정
```

### PROGRESS.md 비대해질 때 (또는 월이 바뀔 때)

```
/archive-progress --dry-run    # 이동 대상 미리 확인
/archive-progress              # 당월 이외 entries를 .kiro/progress/YYYY-MM.md로 이동
```

세션 시작 시 AI가 자동으로 당월 이외 entries를 발견하면 archive 후보로 보고합니다 (자동 이동은 사용자 승인 후 실행).

### 작업별 모델 분담 워크플로우 (선택, Phase 9)

계획·구현·피드백 판단은 Opus, 검증은 다른 모델(예: GPT 6.2 Astra)에 맡기는 레시피 `.kiro/workflows/plan-implement-verify.workflow.json`을 실행합니다. 빠른 시작·단계별 가이드로는 레시피가 만들어지지 않으므로 먼저 준비합니다.

두 레시피의 기본 추론 강도는 `high`입니다. JSON 파일 맨 위에서 `modelId`와 같은 위치에 있는 `"effortLevel": "high"`가 공통 설정입니다. 단계별 `modelId`가 달라도 이 값을 상속하므로 실행할 때마다 별도 옵션을 줄 필요가 없습니다. 한 단계만 바꾸려면 그 단계에 `effortLevel`을 지정하세요. `high`를 지원하지 않는 모델은 해당 모델의 기본 강도로 실행됩니다. 이 설정은 일반 채팅에는 영향을 주지 않습니다.

**준비 (한 번만)**
1. 레시피 만들기: 상세 프롬프트 Phase 9의 프롬프트를 채팅에 붙여 넣거나, 예시(`examples/bmw-ml-dataset/.kiro/workflows/`)·템플릿(`templates/workflows/`)을 프로젝트 `.kiro/workflows/`에 복사합니다. 분석·문서형은 `doc-section-review`와 `templates/agents/doc-reviewer.md`를 함께 복사합니다
2. 모델 ID 확인: 채팅에서 `/model`을 열어 레시피의 `modelId` 값이 목록에 있는지 봅니다. 없으면 그 단계의 `modelId`를 목록에 있는 값으로 바꿉니다
3. 검사: 채팅에 "`.kiro/workflows/<레시피>.workflow.json`을 validate_workflow로 검사하고 실행은 하지 마"라고 요청해 오류가 없는지 봅니다. `wf-planner`, `wf-coder`, `semantic_reviewer`는 Kiro 내장 에이전트라 파일이 필요 없습니다. 레시피가 쓰는 커스텀 에이전트(예: `doc-reviewer`)는 이 검사가 잡지 못하므로 `.kiro/agents/`에 파일이 있는지 직접 확인합니다
4. Kiro 설정에서 워크플로우 기능이 켜져 있어야 하고, 워크스페이스를 신뢰(trust)해야 레시피가 로드됩니다

**실행**

```
# IDE 채팅
plan-implement-verify 레시피로 "검증 모듈에 분포 검증 추가" 실행해줘

# CLI
/workflow run plan-implement-verify --task "검증 모듈에 분포 검증 추가"
```

흐름: 계획(Opus) → 구현(Opus) → [검증(Astra) → 피드백 판단·반영(Opus)] 최대 3회.
검증 결과는 `.kiro/workflow-output/review.json`, 반영 판단(ACCEPT / REJECT / DEFER와 이유)은 `triage.md`에 남습니다. 3회 안에 끝나지 않으면 run이 멈추고 결정을 기다립니다.

### 작업 흐름 다이어그램

```
[세션 시작]
    │
    ▼
steering(always) 자동 로드 → PLAN.md + PROGRESS.md + BACKLOG.md 읽기
    │                     (BACKLOG Unblock trigger 점검 + PROGRESS 당월외 entries archive 후보 보고)
    ▼
/status (현황 확인)
    │
    ├── 수동 작업 ──→ 직접 코딩 ──→ 테스트 ──→ PROGRESS 기록 확인
    │
    ├── 내 할 일 ──→ /user-tasks ──→ 발송·승인·로그인 ──→ "H-NN 완료" ──→ 풀린 AI 작업
    │
    └── 자동 작업 ──→ /auto-work --max-tasks N
                          │
                          ├── 작업 선택 (PLAN.md)
                          ├── 실행 (스킬/에이전트 호출)
                          ├── 검증 (테스트/validate)
                          ├── 기록 (PROGRESS.md에 entry 추가 + PLAN.md에서 해당 줄 삭제)
                          └── 반복 (N회까지)
                               │
                               ▼
                          세션 종료: PROGRESS 기록 확인 + /archive-progress (월이 바뀌었을 때)
```

---

## 9. 생성되는 파일 구조

셋업 완료 후 프로젝트에 추가되는 파일들:

```
your-project/
├── PLAN.md                            # 즉시 진행 가능한 작업 TODO ([ ]/[~]/[!] 만, 완료 시 즉시 제거)
├── PROGRESS.md                        # 작업 진행 기록 (당월 entries만)
├── BACKLOG.md                         # 외부 의존성으로 차단된 작업 (해소 시 PLAN으로 승격)
├── USER_TASKS.md                      # 사용자만 할 수 있는 일 (H-NN, PLAN `[사용자]` 줄이 번호로 가리킴)
├── REQUESTS.md                        # (선택) 다른 사람에게 받을 자료·회신 관리표
├── .gitignore                         # ← 핵심 파일 패턴 + graphify-out/ 추가됨
├── graphify-out/                      # (선택) Graphify 지식 그래프 산출물 — 재생성 가능, 커밋 제외
│
└── .kiro/
    ├── steering/                      # 항상 로드되는 규칙 + 필요할 때 첨부하는 참조 문서
    │   ├── product.md                 # always — Project Overview, Core Concepts (진입점)
    │   ├── tech.md                    # always — Tech Stack, Running Commands
    │   ├── structure.md               # always — Folder Structure
    │   ├── agent-rules.md             # always — AI Instructions, 스킬/에이전트 목록, 변경 이력
    │   ├── project-conventions.md     # manual — 프로젝트 규칙
    │   ├── skill-cross-reference.md   # manual — 스킬/에이전트 인덱스
    │   ├── safe-cleanup-strategy.md   # manual — 정리 안전 5단계 모델 (기본 포함)
    │   └── CONTEXT.md                 # manual — 도메인 용어·개념 사전 (기본 포함)
    │
    ├── progress/                      # PROGRESS.md 월별 archive
    │   ├── 2026-03.md                 # 3월 세션 기록
    │   ├── 2026-04.md                 # 4월 세션 기록
    │   └── {YYYY-MM.md}               # 월별로 자동 분할 보관
    │
    ├── skills/                        # 커스텀 스킬 (메인 대화에 지식 주입)
    │   ├── status/SKILL.md            # 프로젝트 현황
    │   ├── auto-work/SKILL.md         # 자율 작업 루프
    │   ├── verify-implementation/SKILL.md  # 통합 검증 (메타)
    │   ├── manage-skills/SKILL.md          # 스킬 유지보수 (메타)
    │   ├── archive-progress/SKILL.md       # PROGRESS.md 월별 archive (메타)
    │   ├── clarify-requirements/SKILL.md   # 실행 전 요구사항 정렬 (grilling, 기본 포함)
    │   ├── diagnose-bug/SKILL.md           # 버그 근본원인 진단 (기본 포함, 분석·문서형은 정적판)
    │   ├── user-tasks/                     # 사용자 할 일 (기본 포함, scripts/user_tasks.py)
    │   ├── track-request/                  # (선택) 요청·회신 이벤트 (scripts/check_requests.py)
    │   ├── draft-message/SKILL.md          # (선택) 메시지 초안 (발송 안 함)
    │   ├── cleanup-deadcode/SKILL.md       # 미사용 코드 정리 (코드 개발형)
    │   ├── cleanup-files/SKILL.md          # 고아 파일·빈 폴더 정리 (코드 개발형)
    │   ├── refactor-safe/SKILL.md          # 동작 보존 리팩토링 (코드 개발형)
    │   ├── tdd/SKILL.md                    # 테스트 선행 Red-Green-Refactor (코드 개발형)
    │   ├── verify-baseline-integrity/      # 기준선 검사 (선택: Git 없는 폴더·분석 기준 고정)
    │   └── {프로젝트별 스킬들}/SKILL.md    # Phase 4에서 추천받아 승인한 스킬들
    │
    ├── agents/                        # 에이전트 (서브에이전트로 별도 컨텍스트에서 자율 실행)
    │   ├── cleanup-auditor.md         # 죽은 코드·기술부채 감사 (기본 포함)
    │   └── {에이전트들}.md
    │
    ├── workflows/                     # (선택, Phase 9) 단계별 모델을 지정한 워크플로우 레시피
    │   └── plan-implement-verify.workflow.json   # 분석·문서형은 doc-section-review.workflow.json
    ├── workflow-output/               # (선택) 레시피 실행 산출물 plan/review/triage — 커밋 제외
    └── baseline/                      # (선택, Phase 7) 분석 기준 소스의 해시 manifest — Git 없는 폴더·분석 기준 고정용
```

> 분석·문서형이나 저장소 사본이 Git이 아닌 경우, 위 파일들을 저장소 안이 아니라 저장소의 **상위 폴더(Kiro 워크스페이스 루트)**에 둘 수 있습니다 (상세 프롬프트 Phase 3).

### 각 파일의 역할

| 파일 | 역할 | 수정 주체 |
|------|------|----------|
| `.kiro/steering/{product,tech,structure,agent-rules}.md` | 모든 대화에 자동 포함되는 지시사항 (`inclusion: always`) | 사용자 + AI |
| `PLAN.md` | **즉시 진행 가능한** 미완료 작업 목록 (TODO) — `[x]` 사용 금지, 완료 시 즉시 PROGRESS.md로 이관 | AI가 자동 갱신 |
| `PROGRESS.md` | **당월** 완료 작업 기록 (Active 테이블 + 이번 달 세션 요약) | AI가 세션별 기록 + 자동 archive |
| `.kiro/progress/YYYY-MM.md` | 과거 월 PROGRESS archive — 월별로 자동 분할 보관 | `/archive-progress` 스킬이 생성/갱신 |
| `BACKLOG.md` | 외부 의존성 차단 작업 ([BL-NN] + Blocker/Unblock trigger/Owner/Linked PLAN) | AI 제안 + 사용자 승인 후 PLAN 승격 |
| `USER_TASKS.md` | 사용자만 할 수 있는 일 (`H-NN`, 기한, 끝나면 AI가 할 일) — 끝나면 행을 지우고 PROGRESS.md에 근거 | `/user-tasks`로 AI가 갱신, 완료는 사용자가 알림 |
| `REQUESTS.md` | (선택) 요청 묶음(M)·항목의 상태 (초안→발송→회신→해소) | `/track-request`로 AI가 갱신, 발송·회신은 사용자가 알림 |
| `.kiro/skills/*/SKILL.md` | 반복 작업 정형화 (스킬) | 사용자 승인 후 AI 생성 |
| `.kiro/agents/*.md` | 자율 실행 에이전트 | 사용자 승인 후 AI 생성 |
| `.kiro/steering/` 의 나머지 `*.md` | 스킬/에이전트가 참조하는 공유 지식 (`inclusion: manual`, 채팅에서 `#파일명`으로 첨부) | AI가 생성, 사용자 검토 |

---

## 10. 트러블슈팅

### "steering 규칙이 적용되지 않는다"

- `.kiro/steering/`이 **워크스페이스 루트**에 있는지 확인 (Kiro IDE에서 연 폴더 기준)
- 파일 맨 위 frontmatter가 `---`로 시작하고 `inclusion: always`인지 확인 (manual이면 `#파일명`으로 첨부해야 포함됨)
- Kiro 패널의 Agent Steering & Skills 섹션에 파일이 보이는지 확인

```bash
# 프로젝트 루트에서 확인
ls .kiro/steering/
head -3 .kiro/steering/agent-rules.md
```

### "스킬이 /목록에 안 보이거나 자동으로 실행되지 않는다"

- 폴더명과 frontmatter `name`이 같은지, `name`이 소문자·숫자·하이픈만 쓰는지 확인
- `description`에 실제 요청에서 쓰는 키워드가 들어 있는지 확인 (자동 활성화는 description 매칭으로만 동작)
- 슬래시 명령 뒤 인자가 반영되지 않으면, 본문에 `$ARGUMENTS`가 남아 있지 않은지 확인 (Kiro IDE는 치환하지 않음)

### "프롬프트를 넣었는데 파일이 만들어지지 않는다"

- 채팅 입력창 아래 막대의 에이전트 이름을 확인합니다. **Plan** 에이전트는 읽기 전용이라 파일을 만들지 않습니다. "Default"로 바꾸고 다시 붙여 넣습니다
- Spec·Bug Fix·Quick Spec 에이전트로 시작했다면 requirements/design 문서부터 만들려고 합니다. 새 세션을 열어 워크플로우 에이전트를 고르지 말고 채팅창에 바로 붙여 넣습니다
- 파일 쓰기 권한을 묻는 창이 뜨면 허용해야 진행됩니다

### "/로 시작하는 명령이 없다고 나온다"

- 이 가이드가 기본으로 만드는 스킬만 있습니다 ([8. 셋업 후 일상 워크플로우](#8-셋업-후-일상-워크플로우)의 자주 쓰는 명령). 예시 프로젝트의 `/validate-dataset` 같은 스킬은 그 프로젝트용이라 자동으로 생기지 않습니다
- 만들었는데 안 보이면 아래 "스킬이 /목록에 안 보이거나" 항목을 봅니다

### "워크플로우 레시피를 실행할 수 없다"

- 레시피 파일이 프로젝트 `.kiro/workflows/`에 있는지, 파일 이름이 `*.workflow.json`인지 확인합니다
- Kiro 설정에서 워크플로우 기능이 켜져 있는지, 워크스페이스를 신뢰(trust)했는지 확인합니다
- `validate_workflow` 검사에서 모델 ID 경고가 나오면 `/model` 목록에 있는 ID로 바꿉니다. 없는 ID는 검사를 통과해도 그 단계에서 실패합니다
- 레시피가 커스텀 에이전트(예: `doc-reviewer`)를 쓰면 `.kiro/agents/`에 그 파일이 있어야 합니다. `validate_workflow`는 이 이름을 검사하지 않아, 파일이 없으면 run을 시작할 때 실패합니다
- 코드형 레시피(`plan-implement-verify`)는 `git diff HEAD`로 변경을 봅니다. Git 작업 폴더가 아니면 문서 검토형을 쓰거나 상세 프롬프트 Phase 9 "Git이 아닌 폴더" 방법으로 바꿉니다
- Kiro CLI 2.x는 Markdown 에이전트 파일(`.kiro/agents/*.md`)을 읽지 않습니다. CLI V3 또는 IDE를 쓰거나 JSON으로 만듭니다

### "스킬이 너무 많이 생성되었다"

Phase 4(스킬 설계)에서 AI에게 명확히 지시:

```
스킬은 최대 15개까지만. 가장 자주 쓸 것만 선별해줘.
프로젝트관리 3개 + 파이프라인 3개 + 품질검증 3개 + 에이전트 2개 + 기타 4개 정도.
```

### "스킬의 참조 파일 경로가 잘못되었다"

검증 명령어:

```bash
# 모든 스킬의 참조 파일 경로가 실제 존재하는지 확인
find .kiro/skills -name 'SKILL.md' -exec sh -c '
  grep "^| \`" "$1" | sed "s/.*\`\([^\`]*\)\`.*/\1/" | while read f; do
    ls "$f" 2>/dev/null || echo "MISSING in $1: $f"
  done
' _ {} \;
```

또는 AI에게 직접 요청:

```
모든 스킬의 ## 참조 테이블에 있는 파일 경로를 ls로 검증하고, 존재하지 않는 경로를 수정해줘.
```

### "auto-work가 무한 루프에 빠진다"

안전장치가 작동해야 합니다. 작동하지 않으면:

```
/auto-work --max-tasks 1 --interactive
```

`--interactive`로 매 작업마다 사용자 확인을 거치게 합니다.

### "팀원과 AI 설정을 공유하고 싶다"

**방법 A**: steering·스킬·에이전트만 커밋 (권장)
```bash
# .gitignore 수정: .kiro/steering/, .kiro/skills/, .kiro/agents/ 줄 제거
# PLAN.md, PROGRESS.md, BACKLOG.md, USER_TASKS.md, REQUESTS.md, .kiro/progress/는 개인별 유지
git add .kiro/steering .kiro/skills .kiro/agents && git commit -m "Add Kiro agent setup"
```

**방법 B**: 별도 브랜치로 관리
```bash
git checkout -b ai-setup
git add -f .kiro/steering .kiro/skills .kiro/agents PLAN.md
git commit -m "AI agent environment setup"
# 메인 브랜치에는 머지하지 않음
```

---

## 11. FAQ

### Q: 기존 프로젝트에도 적용할 수 있나?

**A:** 네. 빈 프로젝트든 기존 프로젝트든 상관없이 적용 가능합니다. 기존 프로젝트의 경우 AI가 코드를 분석하여 더 정확한 steering과 스킬을 생성합니다.

### Q: 스킬을 나중에 추가/수정할 수 있나?

**A:** 네. 두 가지 방법이 있습니다:
- **수동**: 스킬은 `.kiro/skills/{name}/SKILL.md`, 에이전트는 `.kiro/agents/{name}.md`를 직접 편집하거나 새로 생성
- **자동**: `/manage-skills`를 실행하면 AI가 코드 변경을 분석하여 스킬/에이전트 추가/수정을 제안

### Q: 영어 프로젝트에도 사용 가능한가?

**A:** 네. Prompt 1의 `{한 줄 설명}`을 영어로 작성하고, 추가 지시를 붙이세요:

```
모든 스킬과 문서를 영어로 작성해줘. 섹션명도 영어로:
## When to Run, ## Related Files, ## Workflow, ## Exceptions
```

### Q: PLAN.md의 TODO 항목이 마음에 들지 않는다

**A:** 직접 수정하거나 AI에게 재생성 요청하세요:

```
PLAN.md를 다시 작성해줘. 다음 우선순위에 집중해:
P0: 테스트 커버리지 80% 달성
P1: API 응답 속도 200ms 이하 최적화
P2: 코드 리팩토링
```

### Q: `KIRO_PROJECT_SETUP_PROMPT.md` 자체를 프로젝트에 포함해야 하나?

**A:** 아니요. 이 파일은 **셋업 시에만 참고하는 가이드**입니다. 셋업이 끝나면 필요 없습니다. 다른 프로젝트에서 재사용하고 싶다면 개인 디렉토리에 보관하세요.

### Q: 빠른 시작과 단계별 가이드의 결과물에 차이가 있나?

**A:** 최종 결과물은 동일합니다. 차이는 **피드백 기회**입니다:
- **빠른 시작**: AI가 스킬을 추천하는 시점에서 1번 검토
- **단계별 가이드**: steering, 스킬 설계, 스킬 생성, 메타 스킬 총 4번 검토

프로젝트 규모가 크거나 특수한 요구사항이 있으면 단계별 가이드를 권장합니다.

### Q: 작업별로 다른 모델을 쓸 수 있나? (예: 계획·구현은 Opus, 검증은 Astra)

**A:** 네. Kiro 워크플로우 레시피는 단계마다 `modelId`를 지정할 수 있습니다. `KIRO_PROJECT_SETUP_PROMPT.md`의 Phase 9와 예시 레시피를 참고하세요. 주의할 점:
- 단계 `modelId`가 레시피 기본값, 부모 세션 모델, 에이전트 파일의 `model`보다 우선합니다. 에이전트 파일의 `model`만으로는 부모 세션 모델에 덮입니다.
- 없는 모델 ID는 실행 중에 실패하므로 `/model`과 `validate_workflow`로 먼저 확인하세요.
- GPT 6.2 Astra는 Kiro Enterprise 대상 Preview 모델이며(접근 제한, US 전용, 출력물 면책 미적용), 비용 배수가 7.2x(272K 토큰 초과 시 14.4x)입니다. 접근이 없으면 검증 단계의 `modelId`만 바꾸면 됩니다.

### Q: 코드를 고치지 않는 분석 작업에도 쓸 수 있나? (예: 인수인계 코드 분석서 작성)

**A:** 네. 상세 프롬프트에 분석·문서형 경로가 있습니다:
- **Phase 1·2**: 기존 업무 문서(작업 리스트, WBS, 회의록)를 먼저 읽고, PLAN은 기존 작업 리스트를 원본으로 만듭니다. steering에는 문서 내용을 복사하지 않고 경로만 적습니다.
- **Phase 3**: 저장소를 고치지 않으므로 작업 파일을 저장소 밖 워크스페이스 루트에 둘 수 있습니다.
- **Phase 4**: 프로젝트 유형을 먼저 판단합니다. 분석·문서형이면 정리 세트·tdd를 빼고 분석 섹션 작성, 문서 근거 검증, 기준선 검사, 읽기 전용 검토 에이전트로 바꿉니다.
- **Phase 7**: Git이 없거나 분석 기준을 고정해야 하면 해시 manifest로 기준선을 검사합니다 ([`templates/skills/verify-baseline-integrity/`](templates/skills/verify-baseline-integrity/)).
- **Phase 9 변형**: 섹션 작성 → 읽기 전용 에이전트의 독립 검증 → 판단·반영 레시피 ([`templates/workflows/doc-section-review.workflow.json`](templates/workflows/doc-section-review.workflow.json)).

### Q: Kiro의 Specs 기능과 PLAN.md는 어떻게 나눠 쓰나?

**A:** 여러 파일에 걸친 기능 개발은 Kiro Spec(`.kiro/specs/{feature}/`의 requirements → design → tasks)으로 진행하고, PLAN.md에는 `Spec: {feature}` 한 줄로 연결하는 것을 권장합니다. `clarify-requirements`는 Spec 없이 처리하는 작은 작업의 실행 전 게이트로 씁니다. 자세한 내용은 `KIRO_PROJECT_SETUP_PROMPT.md`의 Appendix D를 참고하세요.

### Q: Claude Code 원본과 무엇이 다른가?

**A:** 작업 관리 방식(PLAN/PROGRESS/BACKLOG), 품질 기준, 스킬·에이전트 구성은 같습니다. 파일 위치와 형식만 Kiro에 맞췄습니다:

| Claude Code (`claude-code/`) | Kiro (`kiro/`) |
|-----------------------------|----------------------|
| `CLAUDE.md` | `.kiro/steering/` product·tech·structure·agent-rules.md (`inclusion: always`) |
| `.claude/references/` | `.kiro/steering/` (`inclusion: manual`) |
| `.claude/skills/`, `.claude/agents/`, `.claude/progress/` | `.kiro/skills/`, `.kiro/agents/`, `.kiro/progress/` |
| 스킬 `argument-hint`·`allowed-tools`, 본문 `$ARGUMENTS` | 제목 아래 인용 블록의 "입력 인자"·"도구 범위" |
| 에이전트 `tools: Read, Grep, Glob, Bash` | `tools: ["read", "shell"]` (+ 필요 시 `permissions`) |
| `graphify install` | `graphify kiro install` |
| revfactory/harness 플러그인 | 미지원 — Kiro 서브에이전트 파이프라인(DAG·루프)으로 대체 |

---

## 12. 사용 시 주의사항

### 토큰 및 비용

- **전체 셋업에 상당한 토큰을 소비**합니다. 빠른 시작(Prompt 2개)도 약 50K~100K+ 토큰을 사용할 수 있으며, 단계별 가이드(5개)는 그 이상입니다.
- `inclusion: always` steering은 **모든 대화에 자동 포함**됩니다. 파일이 길수록 매 대화마다 토큰이 낭비되므로, 핵심만 간결하게 유지하고 상세 내용은 `inclusion: manual` steering으로 분리하세요.
- 스킬이 많을수록 AI의 시스템 프롬프트가 커집니다. **실제로 자주 쓰는 스킬만** 유지하세요 (10~20개 권장, 30개 초과 시 응답 품질 저하 가능).

### 셋업 전 백업

- 기존에 `.kiro/steering/`(product/tech/structure.md 등), PLAN.md, PROGRESS.md, BACKLOG.md가 있는 프로젝트에서 실행하면 **기존 파일이 덮어씌워질 수 있습니다**. 반드시 실행 전 git commit하거나 백업하세요.
- 스킬 대량 생성(Phase 5) 전에도 현재 상태를 커밋해두면 `git checkout`으로 원복할 수 있습니다.

### AI 생성물 검토 필수

- **PLAN.md의 TODO 항목**은 AI가 프로젝트를 분석하여 자동 생성한 것입니다. 실제로 의미 있는 작업인지, 우선순위가 적절한지 반드시 사람이 검토하세요.
- **스킬의 `## 참조` 파일 경로**가 실제로 존재하는지 확인하세요. AI가 추측으로 경로를 생성하는 경우가 있습니다.
- `structure.md`의 **Folder Structure**가 실제 프로젝트 구조와 일치하는지 확인하세요. 누락된 디렉토리나 잘못된 설명이 있으면 이후 세션에서 AI가 잘못된 판단을 합니다.

### auto-work (자율 루프) 안전

- `auto-work`는 AI가 **자율적으로 코드를 수정**합니다. 처음 사용할 때는 반드시 `--max-tasks 1 --interactive`로 시작하여 AI의 작업 방식을 확인하세요.
- 자율 루프 중 테스트가 실패하면 `[!]` 상태로 표시하고 건너뛰지만, **부분적으로 수정된 코드가 남을 수 있습니다**. 실행 전 clean working tree 상태를 유지하세요.
- 프로덕션 코드에서는 `auto-work` 결과를 반드시 사람이 리뷰한 후 커밋하세요.

### .gitignore 전략

- 기본 설정은 PLAN.md, PROGRESS.md, BACKLOG.md, USER_TASKS.md, REQUESTS.md, `.kiro/steering/`, `.kiro/skills/`, `.kiro/agents/`, `.kiro/progress/` 모두 `.gitignore`에 추가합니다. 이렇게 하면 **팀원과 AI 설정을 공유할 수 없습니다**.
- `.kiro/` 전체를 `.gitignore`에 넣지 마세요. `.kiro/settings/`(MCP·권한), `.kiro/specs/`, `.kiro/hooks/` 등 이 셋업과 무관한 Kiro 설정까지 빠집니다.
- 팀 공유가 필요하면 `.kiro/steering/`을 `.gitignore`에서 제거하여 커밋하고, PLAN.md/PROGRESS.md/BACKLOG.md/USER_TASKS.md/REQUESTS.md는 개인별로 유지하는 것을 권장합니다.
- BACKLOG.md를 팀과 공유하면 외부 의존성 차단 현황을 함께 추적할 수 있어 유용합니다. 팀 단위 운영을 원하면 BACKLOG.md만 별도로 커밋하는 전략도 가능합니다.
- `.kiro/skills/`와 `.kiro/agents/`를 팀과 공유하려면 별도 브랜치로 관리하거나, `.gitignore`에서 해당 패턴을 제거하세요 (Kiro 문서도 팀이 같은 워크플로우를 쓰도록 `.kiro/skills/`의 버전 관리를 권장).

### 프로젝트 구조 변경 시

- 프로젝트 구조(폴더명, 파일 위치)를 변경하면 **스킬/에이전트의 `## 참조` 경로가 깨집니다**. 구조 변경 후 `/manage-skills`를 실행하거나, 수동으로 경로를 업데이트하세요.
- steering의 `structure.md`도 함께 갱신해야 합니다. 오래된 구조 정보는 AI의 판단을 오도합니다.

### 다른 AI 도구와의 관계

- 이 셋업은 **Kiro용**입니다. steering과 `.kiro/agents/`는 다른 AI 도구가 인식하지 않습니다. Claude Code용 원본은 저장소의 `claude-code/` 폴더에 있습니다.
- 여러 도구가 같은 규칙을 읽게 하려면 steering 대신 루트 `AGENTS.md`를 쓰는 방법이 있습니다. Kiro는 `AGENTS.md`를 항상 포함합니다 (inclusion 모드는 없음).
- 한 프로젝트에서 여러 도구를 함께 쓰면 **규칙 원본은 한 곳**에 둡니다. 다른 도구의 규칙 파일이 이미 원본이면 그대로 두고, steering에는 원본을 읽으라는 지시와 Kiro에서만 다른 점만 적습니다. 같은 규칙을 두 곳에서 고치면 한쪽만 바뀌어 어긋납니다.
- 여러 도구가 같은 작업 공간에서 동시에 일하면(예: 터미널 여러 개에 도구별 세션을 띄울 때) PLAN의 담당 표시에 도구 이름을 넣고(`[~] (kiro)`), 다른 도구가 잡은 항목과 그 파일은 건드리지 않습니다. 공유 문서는 저장 직전에 다시 읽습니다.

### 대규모 프로젝트

- 파일 수가 수천 개인 모노레포에서는 Phase 1의 프로젝트 분석이 **오래 걸리거나 불완전**할 수 있습니다. 이 경우 분석 범위를 명시하세요:
  ```
  이 프로젝트의 src/ 디렉토리만 분석하여 steering 파일을 생성해줘. node_modules/와 dist/는 무시해.
  ```
- `structure.md`에 모든 폴더를 나열하지 마세요. 핵심 디렉토리만 포함하고 나머지는 생략합니다.

### 세션 간 상태 관리

- **PLAN.md, PROGRESS.md, BACKLOG.md, `.kiro/progress/`가 유일한 지속 상태**입니다. 이 파일들이 손상/삭제되면 작업 이력과 차단 작업 목록을 복구할 수 없습니다. 중요한 마일스톤 후에는 수동 백업을 권장합니다.
- PROGRESS.md 월별 archive는 `/archive-progress` 실행 시점에만 분할됩니다. 자동 이동 전 항상 사용자 승인을 거치며, `--dry-run`으로 이동 대상을 먼저 확인할 수 있습니다.
- 멀티 에이전트(여러 Kiro 세션 또는 다른 도구 세션 병렬) 사용 시, PLAN.md의 `[~]` 잠금 규칙을 지키지 않으면 **같은 파일을 동시에 수정하는 충돌**이 발생할 수 있습니다.

### PROMPT 파일 관리

- `KIRO_PROJECT_SETUP_PROMPT.md`와 이 가이드(`README.md`)는 **셋업 시에만 참고하는 문서**입니다. 셋업 완료 후 프로젝트에 남겨둘 필요 없습니다.
- 다른 프로젝트에서 재사용하려면 개인 디렉토리(`~/docs/` 등)에 보관하세요.

---

## 참고 문서

| 문서 | 위치 | 용도 |
|------|------|------|
| 셋업 프롬프트 (Kiro) | `KIRO_PROJECT_SETUP_PROMPT.md` | 8 Phase + 선택 Phase 9 (모델 분담 워크플로우) + Appendix A/B/C/D |
| 모델 분담 레시피 예시 | `examples/bmw-ml-dataset/.kiro/workflows/plan-implement-verify.workflow.json` | 계획·구현·판단 Opus 5.5 / 검증 GPT 6.2 Astra |
| 분석·문서형 템플릿 | [`templates/`](templates/) | 기준선 검사 스킬, 읽기 전용 검토 에이전트, 문서 검토형 레시피 |
| 셋업 프롬프트 (Claude Code 원본) | [`../claude-code/CLAUDE_CODE_PROJECT_SETUP_PROMPT.md`](../claude-code/CLAUDE_CODE_PROJECT_SETUP_PROMPT.md) | Claude Code용 원본 |
| 이 사용 설명서 | `README.md` | 실전 사용법 + 복사-붙여넣기 프롬프트 |
