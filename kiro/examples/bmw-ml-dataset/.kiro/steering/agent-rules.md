---
inclusion: always
---

# Agent Rules — BMW ML Dataset

> 프로젝트 개요는 `product.md`, 기술 스택·명령어는 `tech.md`, 폴더 구조는 `structure.md`에 있다 (모두 `inclusion: always`).

## AI Instructions

1. 생성 결과물(`data/processed/`, `data/final/`)을 직접 수정하지 말고, `src/` 소스 코드를 수정하여 파이프라인을 재실행할 것
2. 코드 수정 전 대상 파일을 반드시 읽은 후 수정할 것
3. 코드 변경 후 반드시 `pytest tests/ -v`를 실행하여 전체 PASS 확인할 것
4. 명시적 요청 없이 git commit/push하지 말 것
5. 서브에이전트 병렬 실행 시 동시 최대 3개로 제한할 것
6. 세션 시작 시 PLAN.md, PROGRESS.md, BACKLOG.md를 먼저 읽고 현재 상태를 보고할 것
7. 세션 시작 시 BACKLOG.md의 Unblock trigger를 점검하고, 해소된 항목이 있으면 사용자에게 PLAN.md 승격 여부를 물어볼 것 (자동 승격 금지)
8. 세션 시작 시 PROGRESS.md의 세션 날짜를 점검하여 당월 이외 entries가 있으면 `/archive-progress` 사용을 사용자에게 제안할 것 (자동 이동 금지 — 사용자 승인 후 `.kiro/progress/YYYY-MM.md`로 이동)
9. 작업 시작 시 PLAN.md에서 해당 항목을 `[~]`로 변경하고 담당자를 기록할 것
10. 작업 진행 중 외부 의존성(BMW 보안팀 승인, DVC remote, 인프라팀 자원 등)으로 막히면 `[!]` 표시 후 BACKLOG.md로 이동하고, Blocker / Unblock trigger / Owner / Linked PLAN section을 명시할 것
11. 작업 완료 시 **PROGRESS.md에 세션 기록을 추가하고 PLAN.md에서 해당 줄을 즉시 삭제할 것** (`[x]` 표시 금지 — 완료 이력은 PROGRESS.md가 단일 출처. BACKLOG 이동/승격 사실은 PROGRESS.md에 포함)
12. 다른 에이전트가 `[~]` 상태인 작업은 가져가지 말 것

## Custom Skills & Agents

### Skills (`.kiro/skills/`)

> description이 요청과 맞으면 자동으로 활성화되고, 채팅에서 `/스킬명`으로 직접 실행할 수도 있다.

| Skill | 설명 | 사용 상황 |
|-------|------|----------|
| `/validate-dataset` | 데이터셋 품질 검증 (스키마, 분포, 중복) | 파이프라인 실행 후, PR 생성 전 |
| `/pipeline` | 전체 파이프라인 순차 실행 | 데이터 갱신이 필요할 때 |
| `/status` | 프로젝트 현황 대시보드 | 세션 시작 시, 작업 전환 시 |
| `/auto-work` | PLAN.md 기반 자율 작업 루프 | 반복 작업 자동화 시 |
| `/verify-implementation` | 전체 검증 스킬 통합 실행 | 기능 구현 완료 후 |
| `/manage-skills` | 스킬 유지보수 및 갱신 | 코드 구조 변경 후 |
| `/archive-progress` | PROGRESS.md 당월 이외 entries를 `.kiro/progress/YYYY-MM.md`로 이관 | PROGRESS.md가 비대해질 때, 월이 바뀐 후 |
| `/cleanup-deadcode` | 미사용 import·함수·도달불가 코드 안전 정리 (5단계 모델) | 기능 구현 완료 후, PR 생성 전 |
| `/cleanup-files` | 고아 파일·빈 폴더·임시 파일 안전 정리 | 구조 재구성 후, PR 생성 전 |
| `/refactor-safe` | 동작 보존 소규모 리팩토링 (테스트 가드) | 중복 추출·네이밍·함수 분리 시 |
| `/clarify-requirements` | 실행 전 요구사항 정렬 (grilling, 수용 기준 확정) | 작업이 모호할 때, auto-work 실행 직전 |
| `/tdd` | 테스트 선행 Red-Green-Refactor | 새 로직 구현 시, 회귀 테스트 심을 때 |
| `/diagnose-bug` | 버그 근본원인 진단 (grep 전 graphify) | 테스트 실패·파이프라인 오류 시 |

### Agents (`.kiro/agents/`)

> description이 작업과 맞으면 서브에이전트로 자동 위임된다. "`quality-auditor` 에이전트로 점검해줘"처럼 직접 요청할 수도 있다.

| Agent | 설명 |
|-------|------|
| `quality-auditor` | 데이터셋 품질 종합 감사 — 자동 위임으로 품질 이슈 탐지 |
| `cleanup-auditor` | 죽은 코드·파일·기술부채 종합 감사 — 자동 위임으로 정리 후보 발굴 (제안만, 삭제 안 함. 삭제 계열 셸 명령은 `permissions`로 차단) |

### Workflows (`.kiro/workflows/`)

> 단계마다 다른 모델을 쓰는 레시피. 채팅에서 "plan-implement-verify 레시피로 {작업} 실행해줘" (CLI: `/workflow run plan-implement-verify --task "..."`). 실행 산출물은 `.kiro/workflow-output/`에 남는다.

| Recipe | 흐름 | 모델 |
|--------|------|------|
| `plan-implement-verify` | 계획 → 구현 → [검증 → 피드백 판단·반영] 최대 3회 | 계획·구현·판단: `claude-opus-5.5` / 검증: `gpt-6.2-astra` |

- 검증 피드백은 그대로 반영하지 않는다. 판단 단계가 finding마다 코드를 확인해 ACCEPT / REJECT / DEFER로 판정하고, ACCEPT만 반영한다
- 3회 안에 끝나지 않으면 run이 멈추고 사용자 판단을 기다린다

### 참조 문서 (`.kiro/steering/`, `inclusion: manual`)

> 항상 로드되지 않는다. 스킬·에이전트는 경로로 읽고, 사용자는 채팅에서 `#파일명`으로 첨부한다.

| File | 용도 |
|------|------|
| `CONTEXT.md` | 도메인 용어·개념·약어 사전 |
| `project-conventions.md` | 코딩·디렉토리·품질·Git 컨벤션 |
| `safe-cleanup-strategy.md` | 정리·리팩토링 안전 5단계 모델 |
| `skill-cross-reference.md` | 스킬/에이전트 인덱스와 의존 관계 |
