---
inclusion: manual
---

# Skill Cross-Reference — BMW ML Dataset

## 스킬 인덱스

| 스킬 | 카테고리 | 설명 | 주요 참조 파일 |
|------|---------|------|--------------|
| `validate-dataset` | 품질검증 | 데이터셋 PASS/FAIL 검증 | `src/validate/`, `configs/validate.yaml` |
| `pipeline` | 파이프라인 | 전체 파이프라인 순차 실행 | `src/`, `configs/` |
| `status` | 프로젝트관리 | 현황 대시보드 | `PLAN.md`, `PROGRESS.md` |
| `auto-work` | 프로젝트관리 | 자율 작업 루프 | `PLAN.md`, `PROGRESS.md` |
| `verify-implementation` | 메타 | 통합 검증 오케스트레이터 | `.kiro/skills/validate-*` |
| `manage-skills` | 메타 | 스킬 유지보수 | `.kiro/skills/`, `.kiro/agents/` |
| `cleanup-deadcode` | 정리 | 미사용 import·함수·도달불가 코드 정리 | `src/`, `safe-cleanup-strategy.md` |
| `cleanup-files` | 정리 | 고아 파일·빈 폴더·임시 파일 정리 | `src/`, `safe-cleanup-strategy.md` |
| `refactor-safe` | 리팩토링 | 동작 보존 소규모 리팩토링 | `src/`, `tests/`, `project-conventions.md` |
| `clarify-requirements` | 요구사항 정렬 | 실행 전 요구사항 정렬 (grilling) | `PLAN.md`, `CONTEXT.md` |
| `tdd` | 품질검증 | 테스트 선행 Red-Green-Refactor | `tests/`, `src/`, `CONTEXT.md` |
| `diagnose-bug` | 분석·진단 | 버그 근본원인 진단 (grep 전 graphify) | `src/`, `tests/`, `CONTEXT.md` |

## 에이전트 인덱스

| 에이전트 | 설명 | 자동 위임 조건 |
|---------|------|--------------|
| `quality-auditor` | 데이터셋 품질 종합 감사 | 데이터 품질 관련 질문, 파이프라인 실행 후 |
| `cleanup-auditor` | 죽은 코드·파일·기술부채 종합 감사 (제안만) | 정리/리팩토링/죽은 코드 질문, PR 생성 전 |

## 의존 관계

```
pipeline ──→ validate-dataset    (파이프라인 완료 후 검증)
auto-work ──→ pipeline           (작업 유형에 따라 호출)
auto-work ──→ validate-dataset   (작업 완료 후 검증)
verify-implementation ──→ validate-dataset  (통합 검증 시 호출)
manage-skills ──→ verify-implementation     (스킬 수정 후 재검증)
cleanup-auditor ──→ cleanup-deadcode        (발굴 후보를 실제 제거)
cleanup-auditor ──→ cleanup-files           (발굴 후보를 실제 제거)
cleanup-auditor ──→ refactor-safe           (중복·복잡도 핫스팟 리팩토링)
cleanup-deadcode ──→ refactor-safe          (죽은 코드 제거 후 구조 정리)
auto-work ──→ clarify-requirements          (실행 직전 요구사항 게이트)
clarify-requirements ──→ tdd                (수용 기준을 테스트로 옮김)
tdd ──→ refactor-safe                       (Green 상태에서 구조 정리)
diagnose-bug ──→ tdd                        (버그 재발 방지 회귀 테스트)
```

## 파일-스킬 매핑

| 파일/디렉토리 | 관련 스킬 |
|-------------|----------|
| `src/collect/` | pipeline |
| `src/preprocess/` | pipeline |
| `src/augment/` | pipeline |
| `src/validate/` | pipeline, validate-dataset |
| `configs/` | pipeline, validate-dataset |
| `data/` | validate-dataset, quality-auditor |
| `PLAN.md` | status, auto-work |
| `PROGRESS.md` | status, auto-work |
| `src/` (정리 관점) | cleanup-deadcode, cleanup-files, refactor-safe, cleanup-auditor |
