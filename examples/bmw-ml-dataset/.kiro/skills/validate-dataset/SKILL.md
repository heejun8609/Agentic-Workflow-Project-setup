---
name: validate-dataset
description: 데이터셋 품질을 검증합니다 — 스키마, 분포, 중복, 슬롯 커버리지를 점검하고 PASS/FAIL 판정합니다. 파이프라인 실행 후 또는 PR 생성 전에 사용합니다.
---

# 데이터셋 품질 검증

> **입력 인자**: `/validate-dataset` 뒤에 `[선택사항: --stage raw|processed|final]` 형식으로 입력 (생략 시 기본값)
> **도구 범위**: 파일을 직접 편집하지 않음 (읽기와 명령 실행만)

입력 인자로 지정된 스테이지(기본: `final`)의 데이터셋을 검증합니다.

## 실행 시점

- 파이프라인(`/pipeline`) 실행 완료 후
- PR 생성 전 품질 게이트로
- 데이터 증강 설정 변경 후
- 새로운 원본 데이터 추가 후

## 참조

| File | Purpose |
|------|---------|
| `configs/validate.yaml` | 검증 기준 설정 (임계값, 스키마) |
| `src/validate/schema.py` | 스키마 검증 로직 |
| `src/validate/distribution.py` | 분포 검증 로직 |
| `data/final/` | 최종 데이터셋 디렉토리 |
| `.kiro/steering/project-conventions.md` | 프로젝트 품질 기준 |

## 워크플로우

### Step 1: 스키마 검증

데이터셋의 컬럼명, 타입, 필수 필드를 `configs/validate.yaml`의 스키마 정의와 대조합니다.

```bash
python -m src.validate --check schema --stage final
```

- **PASS**: 모든 컬럼이 스키마와 일치하고 필수 필드에 null이 0%
- **FAIL**: 컬럼 누락, 타입 불일치, 또는 필수 필드 null > 0% → 스키마 정의 또는 전처리 로직 수정

### Step 2: 분포 검증

각 피처의 분포가 기대 범위 내에 있는지 확인합니다.

```bash
python -m src.validate --check distribution --stage final
```

- **PASS**: 모든 피처의 평균/표준편차가 기대 범위 ±2σ 이내
- **FAIL**: 범위 이탈 피처 발견 → 증강 설정 조정 또는 이상치 처리 추가

### Step 3: 중복 검증

동일 레코드 또는 유사 레코드의 중복률을 검사합니다.

```bash
python -m src.validate --check duplicates --stage final
```

- **PASS**: 완전 중복 0%, 유사 중복 < 1%
- **FAIL**: 중복률 초과 → 전처리 또는 증강 로직의 중복 제거 강화

### Step 4: 슬롯 커버리지

전체 슬롯 중 유효 데이터가 있는 비율을 확인합니다.

- **PASS**: 커버리지 ≥ 95%
- **FAIL**: 커버리지 < 95% → 누락 슬롯에 대한 수집 또는 증강 보완

## 결과 출력

```markdown
## 데이터셋 검증 결과

| 항목 | 결과 | 상세 |
|------|------|------|
| 스키마 검증 | ✅ PASS | 컬럼 15/15 일치, null 0% |
| 분포 검증 | ✅ PASS | 모든 피처 ±2σ 이내 |
| 중복 검증 | ✅ PASS | 완전 중복 0%, 유사 0.3% |
| 슬롯 커버리지 | ⚠️ FAIL | 93% (목표 95%) — sensor_temp 슬롯 누락 |

**종합**: 3/4 PASS — sensor_temp 슬롯 보완 필요
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **`data/raw/` 스테이지의 결측치** — 원본 데이터는 전처리 전이므로 결측치가 있을 수 있습니다. `--stage raw`에서는 스키마 검증만 수행합니다.
2. **증강 데이터의 분포 편향** — SMOTE 증강 후 소수 클래스의 분포가 원본과 다를 수 있으며, 이는 의도된 오버샘플링 결과입니다.
3. **테스트 픽스처 데이터** — `tests/fixtures/` 하위의 소규모 테스트 데이터는 검증 대상이 아닙니다.
