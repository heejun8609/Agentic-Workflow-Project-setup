---
name: manage-skills
description: 코드 변경에 따라 스킬/에이전트를 유지보수합니다 — git diff를 분석하여 스킬 커버리지를 매핑하고 UPDATE/CREATE를 제안합니다. 코드 구조 변경 후 사용합니다.
---

# 스킬/에이전트 유지보수

> **입력 인자**: `/manage-skills` 뒤에 `[선택사항: --auto-apply]` 형식으로 입력 (생략 시 기본값)

현재 세션의 코드 변경사항을 분석하여 스킬/에이전트의 갱신이 필요한지 점검합니다.

## 실행 시점

- 새 기능 구현 후 스킬 커버리지를 확인할 때
- PR 생성 전 스킬 정합성을 점검할 때
- 프로젝트 구조(폴더명, 파일 위치)를 변경한 후

## 참조

| File | Purpose |
|------|---------|
| `.kiro/skills/` | 기존 스킬 디렉토리 |
| `.kiro/agents/` | 기존 에이전트 디렉토리 |
| `.kiro/steering/skill-cross-reference.md` | 스킬 인덱스 |
| `.kiro/steering/agent-rules.md` | 스킬 목록 테이블 |

## 워크플로우

### Step 1: 변경사항 분석

```bash
git diff --name-only HEAD~1
```

변경된 파일 목록을 수집합니다. 주기 점검 시에는 PROGRESS.md의 스킬 실행 결과(성공/실패/우회)도 함께 스캔하여, 반복 실패하거나 사용자가 우회한 스킬을 개선 후보에 포함합니다 (SkillOpt-Sleep 패턴 — 제안만, 적용은 사용자 승인 후).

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

### Step 5: 수정 게이트 (SkillOpt 패턴)

스킬 본문 수정은 전체 재작성 없이 bounded edit(add/delete/replace 최소 diff, 1회 스킬당 최대 3개)로만 적용합니다.

수용 전 Before/After 점검:
- 개선 케이스: 이번 수정이 해결해야 하는 과거 실패 상황 1개 이상
- 회귀 케이스: 기존에 잘 동작하던 대표 상황 2개 이상
- **PASS**: 수정본이 개선 케이스를 해결하고 회귀 케이스를 모두 유지 → 수용
- **FAIL**: 회귀 케이스가 하나라도 깨짐 → 수정 폐기 후 더 작은 edit로 재시도

수정 후 본문이 늘어나기만 하지 않도록 add/delete 균형을 유지합니다.

### Step 6: 자동 업데이트

`--auto-apply` 시 agent-rules.md의 스킬 테이블, `skill-cross-reference.md`, `manage-skills` 자체를 갱신합니다.

## 결과 출력

```markdown
## 스킬 유지보수 결과

| 스킬 | 상태 | 조치 |
|------|------|------|
| validate-dataset | ✅ 최신 | 변경 없음 |
| pipeline | ⚠️ UPDATE | 참조 경로 1건 수정 |
| augment-impact | 🆕 CREATE | 신규 생성 권장 |

**요약**: 1 UPDATE, 1 CREATE 제안 · 수정 게이트: 1 edit 적용, 회귀 0건
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **테스트 파일만 변경된 경우** — `tests/` 하위 파일 변경은 스킬 갱신이 불필요합니다 (테스트 전용 스킬이 있는 경우 제외).
2. **설정 파일 포맷 변경** — `configs/` 파일의 포맷만 변경되고 키/값이 동일하면 스킬 갱신 대상이 아닙니다.
