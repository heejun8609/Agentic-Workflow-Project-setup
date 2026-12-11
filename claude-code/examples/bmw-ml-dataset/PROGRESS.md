# PROGRESS.md — BMW ML Dataset

> **당월 세션 기록만 둔다.** 이전 월 entries는 `.claude/progress/YYYY-MM.md`로 옮긴다 (`/archive-progress`, 사용자 승인 후) — 예: [`.claude/progress/2025-03.md`](.claude/progress/2025-03.md)
> 완료 이력의 단일 출처. 작업이 끝나면 여기에 기록하고 [PLAN.md](PLAN.md)에서 해당 줄을 지운다 (`[x]`로 남기지 않음)
> 외부 의존성으로 막힌 작업은 [BACKLOG.md](BACKLOG.md)

## 진행 중인 작업 (Active)

| ID | 작업 | 담당 | 시작 시간 |
|----|------|------|----------|
| — | 현재 활성 작업 없음 | — | — |

> 작업을 시작하면 이 표에 한 줄을 넣고 PLAN.md 항목을 `[~]`로 바꾼다. 세션 종료 시 표를 비우고 아래에 세션 요약을 쓴다.

## 이번 달 세션 요약

### 2026-05-10 (세션 #5)

- **수행 작업**: PROGRESS.md 월별 archive 도입 — 2025-03 세션 3건(#1~#3)을 `.claude/progress/2025-03.md`로 이관
- **변경 파일**: `PROGRESS.md`, `.claude/progress/2025-03.md` (신규)
- **사용한 스킬/에이전트**: `/archive-progress --dry-run` (성공, 이동 대상 3건 확인) → 사용자 승인 → `/archive-progress` (성공)
- **테스트 결과**: 해당 없음 (코드 변경 없음)
- **다음 권장 작업**: P0 — 데이터 증강 모듈 구현 (`src/augment/`)

### 2026-05-08 (세션 #4)

- **수행 작업**
  - 외부 의존성 작업을 BACKLOG.md로 분리 ([BL-01]~[BL-05]), PLAN.md에는 즉시 진행 가능한 작업만 남김
  - 모킹 데이터로 파이프라인 재실행 → `data/final/dataset_v3.parquet` 재생성 (49,360 샘플)
- **변경 파일**: `BACKLOG.md` (신규), `PLAN.md`, `configs/augment.yaml` (생성 결과물은 직접 수정하지 않고 파이프라인으로 재생성)
- **사용한 스킬/에이전트**
  - `/pipeline` (성공)
  - `/validate-dataset` (부분 실패: 슬롯 커버리지 93%, 목표 95% — `sensor_temp` 슬롯 누락. PLAN.md P1 "슬롯 커버리지 95% 이상 달성"으로 연결)
- **테스트 결과**: `pytest tests/ -v` 20/20 PASS
- **다음 권장 작업**: PROGRESS.md 월별 archive 도입 (2025-03 entries 정리)
