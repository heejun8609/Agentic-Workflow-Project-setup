# PLAN.md — BMW ML Dataset

> 상태: `[ ]` 대기 | `[~]` 진행중 (담당자) | `[!]` 블로커
> **PLAN.md = 지금 즉시 진행 가능한 작업** — 외부 의존성 차단 작업은 [BACKLOG.md](BACKLOG.md) 참조
> **완료 이력**: 당월 = [PROGRESS.md](PROGRESS.md), 과거 월 = `.claude/progress/YYYY-MM.md` (예: `.claude/progress/2025-03.md`)
> **완료 항목은 PLAN.md에 남기지 않는다** — 완료 즉시 PROGRESS.md로 이관 후 본 파일에서 제거

## P0 — Critical (이번 스프린트)

- [ ] 데이터 증강 모듈 구현 — SMOTE, 노이즈 주입 (`src/augment/`)
- [ ] 검증 모듈 구현 — 스키마 검증, 분포 검증 (`src/validate/`)
- [ ] 최종 데이터셋 50K 샘플 달성 (모킹 데이터 기준 — 실차 데이터는 [BL-01](BACKLOG.md) 해소 후 전환)

## P1 — Important (다음 스프린트)

- [ ] 테스트 커버리지 80% 달성 (현재 45%)
- [ ] DVC 파이프라인 로컬 설정 (`dvc.yaml`) — remote 연동은 [BL-02](BACKLOG.md) 해소 후
- [ ] 슬롯 커버리지 95% 이상 달성
- [ ] CI/CD 워크플로우 정의 (`.github/workflows/`) — runner 연동은 [BL-05](BACKLOG.md) 해소 후
- [ ] 데이터 품질 리포트 자동 생성

## P2 — Nice to Have

- [ ] 증강 도메인별 임팩트 분석 도구
- [ ] 데이터 드리프트 감지 모듈

## 잠금 규칙

- `[~]` 상태의 작업은 표시된 담당자만 수정
- 동일 파일을 여러 에이전트가 동시에 수정하지 않을 것
- 블로커 `[!]` 발견 시 즉시 보고하고, 외부 의존성 차단이면 [BACKLOG.md](BACKLOG.md)로 이동
- BACKLOG → PLAN 승격은 사용자 승인 필수 (자동 승격 금지)
- **작업 완료 시**: PROGRESS.md에 세션 기록 추가 → PLAN.md에서 해당 줄 즉시 삭제 (`[x]` 표시 금지)
