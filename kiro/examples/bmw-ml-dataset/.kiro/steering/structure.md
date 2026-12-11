---
inclusion: always
---

# Structure — BMW ML Dataset

## Folder Structure

```
bmw-ml-dataset/
├── src/
│   ├── collect/          # 원본 데이터 수집 모듈
│   ├── preprocess/       # 전처리 (정규화, 결측치, 인코딩)
│   ├── augment/          # 데이터 증강 (오버샘플링, 노이즈 주입)
│   └── validate/         # 검증 (스키마, 분포, 무결성)
├── data/
│   ├── raw/              # 원본 데이터 (DVC 추적)
│   ├── processed/        # 전처리 완료 데이터
│   └── final/            # 최종 학습 데이터셋
├── tests/                # pytest 테스트
├── configs/              # 파이프라인 설정 YAML
├── scripts/              # 유틸리티 스크립트
├── docs/                 # 프로젝트 문서
├── PLAN.md               # 즉시 진행 가능한 작업 (TODO)
├── PROGRESS.md           # 당월 작업 기록
├── BACKLOG.md            # 외부 의존성으로 막힌 작업
└── .kiro/
    ├── steering/         # 항상 로드되는 규칙(always) + 참조 문서(manual)
    ├── skills/           # 스킬 (/스킬명)
    ├── agents/           # 커스텀 에이전트 (서브에이전트로 위임)
    ├── workflows/        # 단계별 모델을 지정한 워크플로우 레시피
    ├── workflow-output/  # 레시피 실행 산출물 (plan/review/triage, 커밋 제외)
    └── progress/         # PROGRESS.md 월별 archive
```
