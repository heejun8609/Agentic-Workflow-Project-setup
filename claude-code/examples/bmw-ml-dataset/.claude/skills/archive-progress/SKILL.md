---
name: archive-progress
description: PROGRESS.md의 당월 이외 entries를 월별로 분할하여 `.claude/progress/YYYY-MM.md`로 이관합니다. PROGRESS.md가 비대해지지 않도록 월 단위로 보관합니다.
argument-hint: "[--dry-run] [--month YYYY-MM]"
allowed-tools: Read, Write, Edit, Bash, Grep
---

# PROGRESS 월별 분할 보관

`$ARGUMENTS`에 따라 PROGRESS.md의 세션 entries를 월별 archive 파일(`.claude/progress/YYYY-MM.md`)로 이동합니다.

## 실행 시점

- 세션 시작 시 AI가 당월 이외 entries를 발견했을 때 (사용자 승인 후 실행)
- PROGRESS.md가 비대해졌다고 판단될 때 (수동)
- 월이 바뀐 후 첫 작업 시작 전 정리
- `/wrap-up` 실행 시 옵션으로 함께 호출

## 참조

| File | Purpose |
|------|---------|
| `PROGRESS.md` | 분할 대상 (당월 entries만 유지) |
| `.claude/progress/` | 월별 archive 디렉토리 |
| `.claude/progress/2025-03.md` | archive 파일 형식 예시 |
| `CLAUDE.md` | AI 규칙 (자동 이동 금지 규칙 확인) |

## 워크플로우

### Step 1: 세션 entries 스캔

PROGRESS.md의 "이번 달 세션 요약" 섹션에서 `### YYYY-MM-DD (세션 #N)` 형식의 헤더를 모두 추출합니다.

```bash
grep -E '^### [0-9]{4}-[0-9]{2}-[0-9]{2}' PROGRESS.md
```

각 헤더의 `YYYY-MM`을 추출하여 월별로 그룹화합니다.

- **PASS**: 모든 entry가 `### YYYY-MM-DD` 형식
- **FAIL**: 형식이 깨진 entry 발견 시 사용자에게 보고 후 중단 (자동 수정 금지)

### Step 2: 이동 대상 결정

현재 시스템 날짜의 `YYYY-MM`(당월)을 기준으로:
- 당월 entries → PROGRESS.md에 유지
- 당월 이외 entries → archive 후보

`--month YYYY-MM` 옵션이 주어지면 해당 월만 강제 archive 대상으로 처리합니다.

### Step 3: 사용자 승인

이동 대상 목록을 사용자에게 표시합니다:

```
다음 entries를 archive하시겠습니까?
  - 2025-03 (3개 세션) → .claude/progress/2025-03.md
  - 2025-04 (5개 세션) → .claude/progress/2025-04.md
  - 2026-04 (2개 세션) → .claude/progress/2026-04.md
```

- **PASS**: 사용자가 명시적으로 승인 (yes/y/예 등)
- **FAIL**: 거부하거나 응답 없음 → 종료, PROGRESS.md 변경 없음
- `--dry-run` 옵션이면 Step 3까지만 수행하고 종료

### Step 4: archive 파일 생성/append

각 월별로:
1. `.claude/progress/YYYY-MM.md`가 존재하면 헤더 다음에 entries append
2. 없으면 새 파일 생성:
   ```markdown
   # PROGRESS Archive YYYY-MM

   > YYYY년 MM월 PROGRESS.md 세션 기록 archive
   > 이관 시점: <오늘 날짜> (`/archive-progress` 실행)

   ## 세션 요약

   <이동된 entries — 날짜 역순>
   ```

- **PASS**: 모든 archive 파일이 정상 생성/갱신됨
- **FAIL**: 파일 쓰기 실패 시 즉시 중단 (PROGRESS.md는 변경하지 않음)

### Step 5: PROGRESS.md에서 제거

archive에 성공한 entries만 PROGRESS.md에서 제거합니다.
- 헤더 행부터 다음 `### YYYY-MM-DD` 직전까지의 블록을 삭제
- "이번 달 세션 요약" 섹션이 비면 placeholder 메시지 유지

## 결과 출력

| 월 | 이동된 세션 수 | archive 파일 | 상태 |
|----|---------------|------------|------|
| 2025-03 | 3 | `.claude/progress/2025-03.md` | ✅ 신규 생성 |
| 2025-04 | 5 | `.claude/progress/2025-04.md` | ✅ append |
| 2026-04 | 2 | `.claude/progress/2026-04.md` | ✅ 신규 생성 |

**총 10개 세션 이동 완료**. PROGRESS.md는 당월(2026-05) 2개 세션만 유지됩니다.

## 예외사항

다음은 **문제가 아닙니다**:

1. **PROGRESS.md에 당월 entries만 있음** — 이동 대상이 없으므로 "이미 정리됨" 메시지 출력 후 정상 종료합니다.
2. **archive 파일이 이미 존재** — 동일 월에 추가 세션이 발생한 경우입니다. 기존 파일의 "## 세션 요약" 섹션에 append합니다 (덮어쓰기 아님).
