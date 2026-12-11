---
inclusion: manual
---

# CONTEXT — BMW ML Dataset 도메인 용어집

> 프로젝트 고유의 **도메인 용어·개념·약어 사전**. 스킬/에이전트가 일관된 용어로 소통하기 위한 단일 출처.
> 새 용어가 등장하면 이 파일을 갱신하고, 스킬이 참조하는 개념이 바뀌면 관련 스킬도 함께 업데이트한다.
> (`clarify-requirements`·`tdd`·`diagnose-bug`가 이 파일을 참조하여 질문·테스트·진단을 프로젝트 언어로 표현한다.)

## 도메인 용어

| 용어 | 정의 | 비고 |
|------|------|------|
| **DTC** | Diagnostic Trouble Code — 차량 고장 코드 | 예측 대상 레이블의 핵심 피처 |
| **슬롯(slot)** | 데이터셋의 피처 카테고리 (sensor, dtc, mileage 등) | "커버리지"는 슬롯 단위로 측정 |
| **증강 비율** | 원본 대비 증강 데이터 비율 | 기본 3x (`configs/augment.yaml`) |
| **커버리지** | 전체 슬롯 중 유효 데이터가 있는 슬롯 비율 | `validate-dataset`의 PASS 기준 지표 |

## 파이프라인 단계 (데이터 흐름)

| 단계 | 모듈 | 입력 → 출력 |
|------|------|-------------|
| 수집 | `src/collect/` | 원본 소스 → `data/raw/` |
| 전처리 | `src/preprocess/` | `data/raw/` → `data/processed/` (정규화·결측치·인코딩) |
| 증강 | `src/augment/` | `data/processed/` → 증강 데이터 (오버샘플링·노이즈) |
| 검증 | `src/validate/` | 스키마·분포·중복·슬롯 커버리지 PASS/FAIL |

> **불변 규칙**: `data/processed/`·`data/final/`은 **생성물**이다. 직접 수정하지 않고 `src/` 수정 후 파이프라인 재실행으로 재생성한다.

## 상태 표기 (PLAN/PROGRESS/BACKLOG 공통)

| 표기 | 의미 |
|------|------|
| `[ ]` | 대기 (즉시 진행 가능) |
| `[~]` | 진행 중 (담당자 표기) |
| `[!]` | 블로커 — BACKLOG로 이동 대상 |
| `[BL-NN]` | BACKLOG 항목 ID |

## 약어

| 약어 | 풀이 |
|------|------|
| **DVC** | Data Version Control — `data/raw/` 버전 추적 |
| **SRP** | Single Responsibility Principle — 함수 분리 기준 |
| **AC** | Acceptance Criteria — `clarify-requirements`가 확정하는 수용 기준 |
| **Red/Green** | TDD 사이클 — 실패 테스트 / 통과 상태 |
