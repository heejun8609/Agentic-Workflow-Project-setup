---
name: pipeline
description: 데이터 파이프라인을 순차 실행합니다 — collect → preprocess → augment → validate 단계를 설정에 따라 실행합니다. 데이터 갱신이 필요할 때 사용합니다.
---

# 데이터 파이프라인 실행

> **입력 인자**: `/pipeline` 뒤에 `[선택사항: --from collect|preprocess|augment|validate] [--config <path>]` 형식으로 입력 (생략 시 기본값)
> **도구 범위**: 파일을 직접 편집하지 않음 (읽기와 명령 실행만)

입력 인자로 시작 단계를 지정하여 파이프라인을 실행합니다 (기본: 전체 실행).

## 실행 시점

- 새로운 원본 데이터가 `data/raw/`에 추가되었을 때
- 전처리/증강 설정(`configs/`)을 변경한 후
- 최종 데이터셋을 재생성해야 할 때
- 정기 데이터 갱신 주기에

## 참조

| File | Purpose |
|------|---------|
| `configs/collect.yaml` | 수집 설정 (소스, 필터) |
| `configs/preprocess.yaml` | 전처리 설정 (정규화, 결측치) |
| `configs/augment.yaml` | 증강 설정 (비율, 방법) |
| `configs/validate.yaml` | 검증 기준 (임계값) |
| `src/collect/` | 수집 모듈 |
| `src/preprocess/` | 전처리 모듈 |
| `src/augment/` | 증강 모듈 |
| `src/validate/` | 검증 모듈 |

## 워크플로우

### Step 1: 환경 확인

```bash
python --version  # 3.11+ 확인
pip list | grep -E "pandas|scikit-learn"
```

### Step 2: 수집 (Collect)

```bash
python -m src.collect --config configs/collect.yaml
```

`data/raw/` 에 원본 데이터를 저장합니다.

### Step 3: 전처리 (Preprocess)

```bash
python -m src.preprocess --config configs/preprocess.yaml
```

결측치 처리, 정규화, 인코딩을 적용하여 `data/processed/`에 저장합니다.

### Step 4: 증강 (Augment)

```bash
python -m src.augment --config configs/augment.yaml
```

SMOTE, 노이즈 주입으로 데이터를 확장합니다.

### Step 5: 검증 (Validate)

```bash
python -m src.validate --config configs/validate.yaml
```

스키마, 분포, 중복을 검증합니다. 실패 시 파이프라인을 중단하고 결과를 보고합니다.

## 결과 출력

```markdown
## 파이프라인 실행 결과

| 단계 | 상태 | 소요 시간 | 출력 |
|------|------|----------|------|
| Collect | ✅ 완료 | 2m 30s | 12,500 레코드 |
| Preprocess | ✅ 완료 | 1m 15s | 12,340 레코드 (결측치 160건 처리) |
| Augment | ✅ 완료 | 3m 45s | 49,360 레코드 (4x 증강) |
| Validate | ✅ PASS | 0m 30s | 4/4 검증 통과 |

**최종 데이터셋**: `data/final/dataset_v3.parquet` (49,360 샘플)
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **`--from` 지정 시 이전 단계 스킵** — 중간 단계부터 실행하면 이전 단계의 출력이 이미 존재한다고 가정합니다.
2. **증강 후 샘플 수 감소** — 중복 제거 단계에서 소폭 감소할 수 있으며, 목표 대비 ±5%는 정상입니다.
