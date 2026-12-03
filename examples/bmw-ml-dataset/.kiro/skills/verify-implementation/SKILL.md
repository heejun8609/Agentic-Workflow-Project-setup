---
name: verify-implementation
description: 모든 검증 스킬을 통합 실행하여 PASS/FAIL 판정을 내립니다 — verify-* 스킬을 순차 실행하고 이슈 수정을 제안합니다. 기능 구현 완료 후 사용합니다.
---

# 통합 검증 오케스트레이터

> **입력 인자**: `/verify-implementation` 뒤에 `[선택사항: --fix-auto]` 형식으로 입력 (생략 시 기본값)

프로젝트에 등록된 모든 검증 스킬을 순차 실행하고 종합 결과를 보고합니다.

## 실행 시점

- 기능 구현이 완료된 후
- PR 생성 전 최종 품질 게이트로
- 정기 점검(weekly) 시

## 참조

| File | Purpose |
|------|---------|
| `.kiro/skills/validate-dataset/SKILL.md` | 데이터셋 검증 스킬 |
| `.kiro/steering/agent-rules.md` | 스킬 목록 및 AI 규칙 |
| `.kiro/steering/skill-cross-reference.md` | 스킬 의존 관계 |

## 워크플로우

### Step 1: 검증 스킬 목록 수집

`.kiro/skills/` 에서 `validate-*` 패턴의 스킬을 검색합니다.

```bash
ls .kiro/skills/validate-*/SKILL.md
```

### Step 2: 순차 실행

각 검증 스킬의 워크플로우를 순서대로 실행하고, 예외사항을 참조하여 false positive를 필터링합니다.

### Step 3: 결과 집계

| 스킬 | 결과 | 상세 |
|------|------|------|
| validate-dataset | ✅ PASS | 4/4 항목 통과 |

### Step 4: 이슈 수정 제안

FAIL 항목이 있으면 수정 방법을 제시합니다. `--fix-auto` 플래그가 있으면 사용자 확인 없이 자동 수정합니다.

### Step 5: 재검증 (수정 시)

수정을 적용한 경우 해당 스킬을 재실행하여 Before/After를 비교합니다.

## 결과 출력

```markdown
## 통합 검증 결과

| 스킬 | 결과 | 상세 |
|------|------|------|
| validate-dataset | ✅ PASS | 스키마, 분포, 중복, 커버리지 모두 통과 |

**종합**: 1/1 스킬 PASS — 모든 검증 통과 ✅
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **검증 스킬이 0개인 경우** — 프로젝트 초기에는 검증 스킬이 없을 수 있으며, "검증 스킬 없음 — /manage-skills로 생성을 권장합니다" 메시지를 출력합니다.
2. **개별 스킬 내부의 면제 케이스** — 각 검증 스킬의 `## 예외사항`에 정의된 면제 케이스는 FAIL로 카운트하지 않습니다.
