---
name: auto-work
description: PLAN.md 기반 자율 작업 루프를 실행합니다 — 우선순위가 높은 미완료 작업을 선택하여 실행, 검증, 기록을 자동으로 반복합니다.
argument-hint: "--max-tasks <N> [--interactive]"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

# 자율 작업 루프

PLAN.md에서 미완료 작업을 자동으로 선택하여 실행합니다. `$ARGUMENTS`에서 `--max-tasks N`으로 반복 횟수를 제한합니다 (기본: 3).

## 실행 시점

- 반복 작업을 AI에게 위임하고 싶을 때
- 여러 P0/P1 작업을 연속으로 처리할 때
- 스프린트 마감 전 남은 작업을 일괄 처리할 때

## 참조

| File | Purpose |
|------|---------|
| `PLAN.md` | 작업 목록 및 우선순위 |
| `PROGRESS.md` | 작업 기록 (당월) |
| `.claude/progress/` | 과거 월 archive (참고용) |
| `CLAUDE.md` | AI 규칙 및 스킬 목록 |
| `.claude/references/skill-cross-reference.md` | 작업-스킬 매핑 |

## 워크플로우

### Step 0: PROGRESS archive 점검

PROGRESS.md의 세션 entries 중 당월(현재 YYYY-MM)이 아닌 항목이 있으면 archive 후보로 보고합니다.
- 발견 시: 사용자에게 `/archive-progress` 실행을 제안 (자동 이동 금지)
- 없으면: 다음 단계로 진행

### Step 1: 작업 선택

PLAN.md에서 `[ ]` 상태이고 우선순위가 가장 높은 작업을 선택합니다.
- P0 > P1 > P2 순서
- 의존 관계가 있는 작업은 선행 작업 완료 후 선택

### Step 2: 요구사항 게이트 & 이해

실행 **전에** 정렬과 이해를 먼저 수행합니다.
- **요구사항 게이트**: 선택한 작업의 수용 기준이 모호하면 `/clarify-requirements`로 사용자와 정렬한 뒤 진행 (명확하면 건너뜀 — 오정렬로 인한 재작업 방지)
- **이해 단계**: 관련 코드 구조를 grep 전에 `graphify query`/`explain`으로 파악 (Graphify 미설치 시 grep/read로 대체)

### Step 3: 잠금 및 실행

선택한 작업을 `[~] (auto-work)`로 표시하고 실행합니다.
- 관련 스킬이 있으면 해당 스킬 호출 (버그 수정은 `/diagnose-bug`, 신규 로직은 `/tdd`)
- 없으면 직접 코드 작성/수정

### Step 4: 검증

작업 완료 후 테스트를 실행합니다.

```bash
pytest tests/ -v --tb=short
```

### Step 5: 기록 및 PLAN.md 정리

- **성공 시**:
  1. PROGRESS.md의 "이번 달 세션 요약"에 세션 entry 추가 (날짜, 수행 작업, 변경 파일, 테스트 결과, 다음 권장 작업)
  2. PLAN.md에서 해당 작업 줄을 **즉시 삭제** (`[x]` 표시 금지 — 완료 이력은 PROGRESS.md가 단일 출처)
- **실패 시**: PLAN.md에서 `[~]`→`[!]`, 실패 원인을 기록하고 다음 작업으로 이동 (PROGRESS.md에는 실패 기록 추가)

### Step 6: 반복 또는 종료

`--max-tasks N`에 도달하면 종료합니다. 아직 남았으면 Step 1로 돌아갑니다.

## 결과 출력

```markdown
## auto-work 실행 결과

| # | 작업 | 결과 | 소요 시간 |
|---|------|------|----------|
| 1 | 데이터 증강 모듈 구현 | ✅ 완료 | 8m |
| 2 | 검증 모듈 구현 | ✅ 완료 | 6m |
| 3 | 테스트 커버리지 80% | ⚠️ 실패 (68%) | 5m |

**완료**: 2/3 작업, **실패**: 1/3 (PLAN.md에 [!] 표시됨)
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **`[!]` 상태 작업 스킵** — 이전에 실패한 작업은 자동으로 건너뜁니다. 수동 해결 후 `[ ]`로 리셋하면 다시 선택됩니다.
2. **`--max-tasks` 도달 전 작업 소진** — 미완료 작업이 `--max-tasks`보다 적으면 가능한 만큼만 실행하고 정상 종료합니다.
