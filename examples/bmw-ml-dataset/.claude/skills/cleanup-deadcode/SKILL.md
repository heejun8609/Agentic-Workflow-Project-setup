---
name: cleanup-deadcode
description: 미사용 코드를 안전하게 정리합니다 — 미사용 import·변수·함수, 도달 불가 분기를 탐지하고 신뢰도 등급별로 분류한 뒤, 사용자 승인 후 제거하고 테스트로 검증합니다. 기능 구현 완료 후 또는 PR 생성 전에 사용합니다.
argument-hint: "[선택사항: --dry-run | --scope <경로>]"
allowed-tools: Read, Grep, Glob, Bash, Edit
---

# 죽은 코드 정리 스킬

`$ARGUMENTS`를 파싱하여 정리 범위(`--scope`)와 모드(`--dry-run`)를 결정하고, 안전 우선 5단계 모델에 따라 미사용 코드를 정리합니다.

## 실행 시점

- 기능 구현이 완료된 후 잔여 미사용 코드를 정리할 때
- PR 생성 전 죽은 코드 게이트로
- 리팩토링 직후 남은 미사용 import/함수를 제거할 때
- `cleanup-auditor` 에이전트가 발굴한 🟢 확실 후보를 실제 제거할 때

## 참조

| File | Purpose |
|------|---------|
| `.claude/references/safe-cleanup-strategy.md` | 5단계 모델·신뢰도 등급·면제 패턴 |
| `src/` | 정리 대상 소스 코드 |
| `tests/` | 제거 후 검증용 테스트 |
| `.claude/references/project-conventions.md` | 코딩 컨벤션 |

## 워크플로우

### Step 1: 탐지 (Detect, 읽기 전용)

`--scope`로 범위를 한정하여 미사용 코드를 스캔합니다. 어떤 파일도 수정하지 않습니다.

```bash
ruff check src/ --select F401,F841        # 미사용 import / 변수
vulture src/ --min-confidence 80           # 미사용 함수 / 도달 불가 코드
```

도구가 없으면 `grep`/`Glob`으로 정의 대비 참조 그래프를 추적합니다.

### Step 2: 분류 (Classify)

탐지 결과에 신뢰도 등급을 부여합니다.

- **PASS**: 모든 후보가 🟢/🟡/🔴 중 하나로 분류됨
- **FAIL**: 등급 판정 불가 항목이 있으면 🔴(보류)로 강등

### Step 3: 격리 & 승인 (Quarantine)

🟢/🟡 후보를 리포트로 제출하고 사용자 승인을 받습니다. 🔴은 제거 대상에서 제외합니다. `--dry-run`이면 여기서 종료합니다.

### Step 4: 제거 후 검증 (Verify)

승인된 항목을 제거한 **직후** 테스트와 린트를 실행합니다.

```bash
pytest tests/ -v
ruff check src/ tests/
```

- **PASS**: 테스트 전체 통과 + 린트 통과 → 제거 확정
- **FAIL**: 즉시 `git checkout`으로 롤백하고 해당 항목을 🔴로 재분류

### Step 5: 보고 (Report)

제거 결과를 요약하고 PROGRESS.md에 세션 기록을 남깁니다.

## 결과 출력

| 등급 | 항목 수 | 제거 | 보류 |
|------|---------|------|------|
| 🟢 확실 | 0 | 0 | 0 |
| 🟡 의심 | 0 | 0 | 0 |
| 🔴 보류 | 0 | — | 0 |

```markdown
**종합**: N개 제거, M개 보류 — 테스트 전체 PASS ✅
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **동적 참조 진입점** — 리플렉션/DI/플러그인 등록/CLI 엔트리포인트는 정적으로 미참조여도 살아 있으므로 🔴로 분류하고 제거하지 않습니다.
2. **공개 API export** — `__all__` 등으로 외부에 노출되는 심볼은 내부 미사용이어도 보존합니다.
3. **생성 산출물** — `data/processed/`, `data/final/`은 정리 대상이 아니며, 미사용 발견 시 생성 스크립트를 점검할 사안입니다.
