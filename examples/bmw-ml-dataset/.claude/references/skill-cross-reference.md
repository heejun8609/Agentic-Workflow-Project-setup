# Skill Cross-Reference — BMW ML Dataset

## 스킬 인덱스

| 스킬 | 카테고리 | 설명 | 주요 참조 파일 |
|------|---------|------|--------------|
| `validate-dataset` | 품질검증 | 데이터셋 PASS/FAIL 검증 | `src/validate/`, `configs/validate.yaml` |
| `pipeline` | 파이프라인 | 전체 파이프라인 순차 실행 | `src/`, `configs/` |
| `status` | 프로젝트관리 | 현황 대시보드 | `PLAN.md`, `PROGRESS.md` |
| `auto-work` | 프로젝트관리 | 자율 작업 루프 | `PLAN.md`, `PROGRESS.md` |
| `verify-implementation` | 메타 | 통합 검증 오케스트레이터 | `.claude/skills/validate-*` |
| `manage-skills` | 메타 | 스킬 유지보수 | `.claude/skills/`, `.claude/agents/` |

## 에이전트 인덱스

| 에이전트 | 설명 | 자동 위임 조건 |
|---------|------|--------------|
| `quality-auditor` | 데이터셋 품질 종합 감사 | 데이터 품질 관련 질문, 파이프라인 실행 후 |

## 의존 관계

```
pipeline ──→ validate-dataset    (파이프라인 완료 후 검증)
auto-work ──→ pipeline           (작업 유형에 따라 호출)
auto-work ──→ validate-dataset   (작업 완료 후 검증)
verify-implementation ──→ validate-dataset  (통합 검증 시 호출)
manage-skills ──→ verify-implementation     (스킬 수정 후 재검증)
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
