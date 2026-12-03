---
name: verify-baseline-integrity
description: 분석 기준 소스 폴더가 기준 시점 이후 바뀌지 않았는지 Git blob hash manifest로 검사하고 PASS/FAIL을 판정합니다 — 분석서가 인용한 행 번호 근거가 아직 유효한지 확인하는 게이트입니다. 세션 시작, 분석서 작성 전, 제출 전, "기준선 확인/재검사/다시 확인", "소스가 바뀌었는지"를 물을 때 사용합니다. 분석 문서 자체의 검증은 문서 검증 스킬이 맡습니다.
---

# 분석 기준선 무결성 검증

> **입력 인자**: `/verify-baseline-integrity` 뒤에 `[--root <폴더> --manifest <파일>]` 형식으로 입력 (생략 시 아래 기본값)
> **도구 범위**: 파일을 직접 편집하지 않음 (읽기와 명령 실행만)

<!-- 템플릿 사용: {기준 폴더}, {기준 이름}, {기준 커밋 또는 날짜}를 프로젝트 값으로 바꾸고, 참조 표의 경로가 실제로 있는지 ls로 확인한다 -->

입력 인자로 받은 폴더의 모든 파일(`__pycache__`, `.DS_Store` 제외)에 대해 `git hash-object`와 같은 값을 계산해 manifest와 비교합니다. 기본값은 `--root {기준 폴더} --manifest .kiro/baseline/{기준 이름}.sha1`입니다.

## 실행 시점

- 세션을 시작할 때 (분석 근거가 유효한지)
- 분석서 섹션이 행 번호를 인용하기 전
- 분석서를 제출하기 전 (`verify-implementation`이 함께 실행)
- 저장소를 새로 받거나 폴더를 옮긴 후

## 참조

| File | Purpose |
|------|---------|
| `.kiro/baseline/{기준 이름}.sha1` | 기준 manifest ({기준 커밋 또는 날짜}) |
| `.kiro/skills/verify-baseline-integrity/scripts/baseline.py` | manifest 생성·검사 스크립트 (표준 라이브러리, Python 3.9+) |
| `{기준 폴더}` | 검사 대상 |

## 워크플로우

### Step 0: 처음 한 번 — manifest 생성 (사용자 승인 후)

```bash
python3 .kiro/skills/verify-baseline-integrity/scripts/baseline.py create \
  --root {기준 폴더} --manifest .kiro/baseline/{기준 이름}.sha1 --note "{기준 커밋 또는 날짜}"
```

기준 커밋을 알면 한 파일 이상을 `git hash-object <파일>` 값(그 커밋의 사본에서)과 대조해 manifest가 그 커밋과 같은지 확인합니다.

### Step 1: 검사

```bash
python3 .kiro/skills/verify-baseline-integrity/scripts/baseline.py check \
  --root {기준 폴더} --manifest .kiro/baseline/{기준 이름}.sha1
```

- **PASS**: changed 0, missing 0, added 0
- **FAIL**: `CHANGED` / `MISSING` / `ADDED` 줄이 하나라도 있음 → Step 2

### Step 2: FAIL 원인 보고

바뀐 파일 목록과 수정 시각을 보고합니다. 파일을 되돌리거나 manifest를 다시 만들지 않습니다. 사용자가 원인과 새 기준을 확인해 주면, 승인 후에만 `create --force`로 새 manifest를 만듭니다.

### Step 3: 기록

FAIL이면 PROGRESS.md에 결과를 적고, 바뀐 파일을 인용한 분석서 섹션을 목록으로 남깁니다.

## 결과 출력

| 항목 | 결과 |
|------|------|
| 기준 manifest | 파일 경로, 파일 수 |
| 판정 | PASS / FAIL |
| 변경 | changed n, missing n, added n (목록) |

## 예외사항

다음은 **문제가 아닙니다**:

1. **`__pycache__/`, `.DS_Store`가 생김** — 검사에서 제외되므로 FAIL이 아닙니다.
2. **실행 환경을 구성하면서 생긴 런타임 파일** — 설정 파일·데이터 폴더가 `ADDED`로 나오면 해당 경로만 확인하고, 소스 파일 변경이 없으면 사용자에게 알린 뒤 PASS로 취급합니다. 자주 생기면 그 경로를 기준 폴더 밖으로 두거나 스크립트 제외 목록에 넣습니다.
