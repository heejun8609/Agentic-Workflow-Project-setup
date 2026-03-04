---
name: manage-skills
description: 코드 변경에 따라 스킬/에이전트를 유지보수합니다 — git diff를 분석하여 스킬 커버리지를 매핑하고 UPDATE/CREATE를 제안합니다. 코드 구조 변경 후 사용합니다.
argument-hint: "[선택사항: --auto-apply]"
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# 스킬/에이전트 유지보수

현재 세션의 코드 변경사항을 분석하여 스킬/에이전트의 갱신이 필요한지 점검합니다.

## 실행 시점

- 새 기능 구현 후 스킬 커버리지를 확인할 때
- PR 생성 전 스킬 정합성을 점검할 때
- 프로젝트 구조(폴더명, 파일 위치)를 변경한 후

## 참조

| File | Purpose |
|------|---------|
| `.claude/skills/` | 기존 스킬 디렉토리 |
| `.claude/agents/` | 기존 에이전트 디렉토리 |
| `.claude/references/skill-cross-reference.md` | 스킬 인덱스 |
| `CLAUDE.md` | 스킬 목록 테이블 |

## 워크플로우

### Step 1: 변경사항 분석

```bash
git diff --name-only HEAD~1
```

변경된 파일 목록을 수집합니다.

### Step 2: 스킬 커버리지 매핑

각 변경 파일이 기존 스킬의 `## 참조` 테이블에 포함되는지 확인합니다.

### Step 3: 갱신 제안

| 스킬 | 상태 | 제안 |
|------|------|------|
| validate-dataset | ⚠️ UPDATE | `src/validate/integrity.py` 추가 필요 |
| — | 🆕 CREATE | `augment-impact` 스킬 신규 생성 권장 |

### Step 4: 품질 기준 적용

스킬 생성/수정 시 Appendix A 체크리스트를 강제합니다:
- `name` 필드 존재 및 디렉토리명 일치
- `## 실행 시점` 3개 이상
- `## 참조` 테이블 형식, 실제 경로
- `## 예외사항` 2개 이상

### Step 5: 자동 업데이트

`--auto-apply` 시 CLAUDE.md의 스킬 테이블, `skill-cross-reference.md`, `manage-skills` 자체를 갱신합니다.

## 결과 출력

```markdown
## 스킬 유지보수 결과

| 스킬 | 상태 | 조치 |
|------|------|------|
| validate-dataset | ✅ 최신 | 변경 없음 |
| pipeline | ⚠️ UPDATE | 참조 경로 1건 수정 |
| augment-impact | 🆕 CREATE | 신규 생성 권장 |

**요약**: 1 UPDATE, 1 CREATE 제안
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **테스트 파일만 변경된 경우** — `tests/` 하위 파일 변경은 스킬 갱신이 불필요합니다 (테스트 전용 스킬이 있는 경우 제외).
2. **설정 파일 포맷 변경** — `configs/` 파일의 포맷만 변경되고 키/값이 동일하면 스킬 갱신 대상이 아닙니다.
