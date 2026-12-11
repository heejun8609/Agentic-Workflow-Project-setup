---
inclusion: always
---

# Tech — BMW ML Dataset

- **Tech Stack**: Python 3.11, pandas, scikit-learn, pytest, DVC
- **Lint / Type**: ruff, mypy (strict)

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

> 코딩·네이밍·품질 기준 상세는 `.kiro/steering/project-conventions.md`(채팅에서 `#project-conventions`)를 참조한다.
