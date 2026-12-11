# Python CLI 작업 규칙

- 실행 위치는 `README.md`가 있는 루트다. Python 표준 라이브러리를 사용한다. 의존성 설치 없이 `python3 -m unittest discover -s tests -v`로 개별 테스트 이름과 결과를 확인한다.
- 집계의 공개 함수는 `textstats/__init__.py`에 있으며, 입력 파일과 출력 형식은 `textstats/__main__.py`에서 처리한다. 함수 테스트만으로 CLI 인수 처리까지 검증됐다고 기록하지 않는다.
- 테스트 클래스는 `unittest.TestCase`, 메서드는 `test_` 접두사를 따른다. 실제 UTF-8 파일이 필요하면 임시 파일을 사용한다. CLI 수동 점검은 `python3 -m textstats README.md`로 할 수 있다.
- 별도 패키징·빌드·린트 명령이 등록돼 있지 않다. 구문 점검이 필요할 때는 `python3 -m compileall -q textstats tests`를 사용하고 이를 패키지 빌드나 린트 결과로 기록하지 않는다.
- 사용자용 실행법은 `README.md`, 작업의 ID·수용 기준은 `docs/TODO.md`에서 읽는다. 배포는 T-3의 담당자 승인이 필요하다.
