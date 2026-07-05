# BMW ML Dataset Project

## Project Overview

BMW 차량 진단 데이터를 활용한 ML 학습용 데이터셋 생성 파이프라인. Python 기반으로 원본 데이터 수집, 전처리, 증강, 검증을 자동화하여 고품질 학습 데이터를 생산한다.

- **Tech Stack**: Python 3.11, pandas, scikit-learn, pytest, DVC
- **Target**: 차량 고장 예측 모델 학습용 데이터셋 (50K+ 샘플)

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
└── docs/                 # 프로젝트 문서
```

## Core Concepts

| 용어 | 설명 |
|------|------|
| **DTC** | Diagnostic Trouble Code — 차량 고장 코드 |
| **슬롯** | 데이터셋의 피처 카테고리 (sensor, dtc, mileage 등) |
| **증강 비율** | 원본 대비 증강 데이터 비율 (기본 3x) |
| **커버리지** | 전체 슬롯 중 유효 데이터가 있는 슬롯 비율 |

> 전체 도메인 용어·약어·파이프라인 흐름은 `.claude/references/CONTEXT.md`(도메인 용어집)를 단일 출처로 참조한다.

## Running Commands

```bash
# 환경 설정
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 파이프라인 실행
python -m src.collect --config configs/collect.yaml
python -m src.preprocess --config configs/preprocess.yaml
python -m src.augment --config configs/augment.yaml
python -m src.validate --config configs/validate.yaml

# 테스트
pytest tests/ -v --cov=src --cov-report=term-missing

# 린트
ruff check src/ tests/
mypy src/
```

## AI Instructions

1. 생성 결과물(`data/processed/`, `data/final/`)을 직접 수정하지 말고, `src/` 소스 코드를 수정하여 파이프라인을 재실행할 것
2. 코드 수정 전 대상 파일을 반드시 Read한 후 Edit할 것
3. 코드 변경 후 반드시 `pytest tests/ -v`를 실행하여 전체 PASS 확인할 것
4. 명시적 요청 없이 git commit/push하지 말 것
5. 서브 에이전트(Task tool) 병렬 처리 시 동시 최대 3개로 제한할 것
6. 세션 시작 시 PLAN.md, PROGRESS.md, BACKLOG.md를 먼저 읽고 현재 상태를 보고할 것
7. 세션 시작 시 BACKLOG.md의 Unblock trigger를 점검하고, 해소된 항목이 있으면 사용자에게 PLAN.md 승격 여부를 물어볼 것 (자동 승격 금지)
8. 세션 시작 시 PROGRESS.md의 세션 날짜를 점검하여 당월 이외 entries가 있으면 `/archive-progress` 사용을 사용자에게 제안할 것 (자동 이동 금지 — 사용자 승인 후 `.claude/progress/YYYY-MM.md`로 이동)
9. 작업 시작 시 PLAN.md에서 해당 항목을 `[~]`로 변경하고 담당자를 기록할 것
10. 작업 진행 중 외부 의존성(BMW 보안팀 승인, DVC remote, 인프라팀 자원 등)으로 막히면 `[!]` 표시 후 BACKLOG.md로 이동하고, Blocker / Unblock trigger / Owner / Linked PLAN section을 명시할 것
11. 작업 완료 시 **PROGRESS.md에 세션 기록을 추가하고 PLAN.md에서 해당 줄을 즉시 삭제할 것** (`[x]` 표시 금지 — 완료 이력은 PROGRESS.md가 단일 출처. BACKLOG 이동/승격 사실은 PROGRESS.md에 포함)
12. 다른 에이전트가 `[~]` 상태인 작업은 가져가지 말 것

## Custom Skills & Agents

### Skills (`.claude/skills/`)

| Skill | 설명 | 사용 상황 |
|-------|------|----------|
| `/validate-dataset` | 데이터셋 품질 검증 (스키마, 분포, 중복) | 파이프라인 실행 후, PR 생성 전 |
| `/pipeline` | 전체 파이프라인 순차 실행 | 데이터 갱신이 필요할 때 |
| `/status` | 프로젝트 현황 대시보드 | 세션 시작 시, 작업 전환 시 |
| `/auto-work` | PLAN.md 기반 자율 작업 루프 | 반복 작업 자동화 시 |
| `/verify-implementation` | 전체 검증 스킬 통합 실행 | 기능 구현 완료 후 |
| `/manage-skills` | 스킬 유지보수 및 갱신 | 코드 구조 변경 후 |
| `/archive-progress` | PROGRESS.md 당월 이외 entries를 `.claude/progress/YYYY-MM.md`로 이관 | PROGRESS.md가 비대해질 때, 월이 바뀐 후 |
| `/cleanup-deadcode` | 미사용 import·함수·도달불가 코드 안전 정리 (5단계 모델) | 기능 구현 완료 후, PR 생성 전 |
| `/cleanup-files` | 고아 파일·빈 폴더·임시 파일 안전 정리 | 구조 재구성 후, PR 생성 전 |
| `/refactor-safe` | 동작 보존 소규모 리팩토링 (테스트 가드) | 중복 추출·네이밍·함수 분리 시 |
| `/clarify-requirements` | 실행 전 요구사항 정렬 (grilling, 수용 기준 확정) | 작업이 모호할 때, auto-work 실행 직전 |
| `/tdd` | 테스트 선행 Red-Green-Refactor | 새 로직 구현 시, 회귀 테스트 심을 때 |
| `/diagnose-bug` | 버그 근본원인 진단 (grep 전 graphify) | 테스트 실패·파이프라인 오류 시 |

### Agents (`.claude/agents/`)

| Agent | 설명 |
|-------|------|
| `quality-auditor` | 데이터셋 품질 종합 감사 — 자동 위임으로 품질 이슈 탐지 |
| `cleanup-auditor` | 죽은 코드·파일·기술부채 종합 감사 — 자동 위임으로 정리 후보 발굴 (제안만, 삭제 안 함) |
