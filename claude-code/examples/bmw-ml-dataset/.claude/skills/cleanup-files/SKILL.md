---
name: cleanup-files
description: 죽은 파일과 빈 폴더를 안전하게 정리합니다 — 어디서도 참조되지 않는 고아 파일, 빈 디렉토리, 임시/중복 파일을 탐지하고 신뢰도 등급별로 분류한 뒤, 사용자 승인 후 제거하고 빌드로 검증합니다. PR 생성 전 또는 프로젝트 구조 정리 시 사용합니다.
argument-hint: "[선택사항: --dry-run | --scope <경로>]"
allowed-tools: Read, Grep, Glob, Bash, Edit
---

# 죽은 파일·빈 폴더 정리 스킬

`$ARGUMENTS`를 파싱하여 정리 범위(`--scope`)와 모드(`--dry-run`)를 결정하고, 안전 우선 5단계 모델에 따라 고아 파일과 빈 폴더를 정리합니다.

## 실행 시점

- PR 생성 전 프로젝트 구조 정리 게이트로
- 모듈/디렉토리 재구성 후 남은 고아 파일을 제거할 때
- 빈 폴더나 임시/중복 파일이 누적되었을 때
- `cleanup-auditor` 에이전트가 발굴한 🟢 확실 후보를 실제 제거할 때

## 참조

| File | Purpose |
|------|---------|
| `.claude/references/safe-cleanup-strategy.md` | 5단계 모델·신뢰도 등급·면제 패턴 |
| `src/` | import 그래프 추적 대상 |
| `.gitignore` | 추적 제외 패턴 (정리 대상 판단 기준) |
| `.claude/references/project-conventions.md` | 디렉토리 구조 규칙 |

## 워크플로우

### Step 1: 탐지 (Detect, 읽기 전용)

빈 폴더, 고아 파일, 임시/중복 파일을 스캔합니다. 어떤 파일도 삭제하지 않습니다.

```bash
find . -type d -empty -not -path './.git/*'                 # 빈 폴더
find . -name '*.tmp' -o -name '*.bak' -o -name '*~'         # 임시 파일
```

고아 파일은 각 소스 파일이 import/include/문자열로 참조되는지 `grep`으로 역추적합니다.

### Step 2: 분류 (Classify)

- **PASS**: 모든 후보가 🟢/🟡/🔴로 분류됨
- **FAIL**: 참조 여부 판정 불가 시 🔴(보류)로 강등

### Step 3: 격리 & 승인 (Quarantine)

🟢/🟡 후보를 리포트로 제출하고 사용자 승인을 받습니다. 🔴은 제외합니다. `--dry-run`이면 종료합니다.

### Step 4: 제거 후 검증 (Verify)

승인된 파일/폴더를 제거한 **직후** 빌드·테스트·import 무결성을 확인합니다.

```bash
pytest tests/ -v
python -c "import src"        # import 그래프 무결 확인 (프로젝트에 맞게 조정)
```

- **PASS**: 빌드·테스트 통과 + import 오류 없음 → 제거 확정
- **FAIL**: 즉시 `git checkout`으로 롤백하고 해당 항목을 🔴로 재분류

### Step 5: 보고 (Report)

제거 결과를 요약하고 PROGRESS.md에 세션 기록을 남깁니다.

## 결과 출력

| 분류 | 항목 수 | 제거 | 보류 |
|------|---------|------|------|
| 빈 폴더 | 0 | 0 | 0 |
| 고아 파일 | 0 | 0 | 0 |
| 임시/중복 | 0 | 0 | 0 |

```markdown
**종합**: N개 제거, M개 보류 — 빌드·테스트 PASS ✅
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **설정·환경 파일** — `configs/`, `.env.example`, CI 워크플로우는 코드에서 직접 import되지 않아도 보존합니다.
2. **생성 산출물 디렉토리** — `data/`, `dist/`, `build/`는 비어 있어도 파이프라인이 채우는 대상이므로 삭제하지 않습니다.
3. **의도적 빈 폴더** — `.gitkeep`이 있는 디렉토리는 구조 유지 목적이므로 정리 대상이 아닙니다.
