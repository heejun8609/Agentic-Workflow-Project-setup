---
inclusion: manual
---

# Project Conventions — BMW ML Dataset

## 코딩 컨벤션

- **언어**: Python 3.11+
- **린터**: ruff (설정: `pyproject.toml`)
- **타입 체커**: mypy (strict 모드)
- **포매터**: ruff format (black 호환)
- **네이밍**: snake_case (함수/변수), PascalCase (클래스), UPPER_CASE (상수)

## 디렉토리 규칙

| 디렉토리 | 규칙 |
|----------|------|
| `src/` | 모든 비즈니스 로직은 여기에 |
| `tests/` | `test_` 접두사, 모듈 구조 미러링 |
| `configs/` | YAML 형식, 환경별 분리 |
| `data/raw/` | 원본 데이터 — 수동 수정 금지 |
| `data/processed/` | 생성 결과물 — 직접 수정 금지, 파이프라인으로 재생성 |
| `data/final/` | 최종 결과물 — 직접 수정 금지 |
| `scripts/` | 유틸리티 스크립트 (일회성 작업) |

## 데이터 품질 기준

| 항목 | 기준 |
|------|------|
| 최소 샘플 수 | 50,000 |
| 슬롯 커버리지 | ≥ 95% |
| 완전 중복률 | 0% |
| 유사 중복률 | < 1% |
| 필수 필드 null | 0% |
| 분포 편차 | ±2σ 이내 |

## 테스트 기준

- 커버리지 목표: 80% 이상
- 모든 PR에 관련 테스트 포함
- 데이터 관련 테스트는 `tests/fixtures/` 의 소규모 샘플 사용

## Git 컨벤션

- 커밋 메시지: `type: 한국어 설명` (feat, fix, refactor, test, docs)
- 브랜치: `feature/`, `fix/`, `refactor/` 접두사
- PR 생성 전 `/verify-implementation` 실행
