# textstats 작업 지침

## 프로젝트

Codex는 이 Git 저장소의 루트에서 시작한다. textstats는 UTF-8 파일의 단어 수, 줄 수, 빈도 상위 단어를 출력하는 Python CLI다. 작업 ID와 완료 기준은 `docs/TODO.md`, 사용자용 실행 안내는 `README.md`에서 읽는다. 일정과 담당은 업무 원본에 명시된 것만 사용한다.

## 기술·명령

- 루트에서 `python3 -m textstats README.md`로 CLI를 실행한다. 이 환경은 Python 3.9.6이며 README의 `python` 대신 `python3`를 쓴다.
- 전체 테스트는 `python3 -m unittest discover -s tests`다. 별도 빌드·린트·CI·배포 설정은 확인되지 않았다. 로컬 테스트에는 자격 증명이 필요하지 않다.

## 구조와 규칙

- `textstats/__init__.py`에 집계 함수, `textstats/__main__.py`에 CLI, `tests/test_textstats.py`에 회귀 테스트가 있다. 진입점이 바뀌면 이 색인을 고친다.
- 편집 전에 파일을 읽는다. 요청 범위를 지키고 생성물은 생성 소스에서 다시 만든다. 구현을 바꾸면 전체 테스트를 실행하고, 실행하지 못한 검사는 미실행 사유를 기록한다.
- 작업 큐를 정리할 때 업무 원본과 기존 진행 기록을 보존한다. 비밀값을 열거나 기록하지 않는다. 명시적 요청이 있을 때만 commit·push·배포·발송·유료 호출을 한다.
- 셋업 파일 공유·추적 방식은 `BACKLOG.md`의 BL-03에서 사용자 결정을 기다린다.
- 프로젝트의 기존 다른 AI 도구 설정은 발견되지 않았다. 링크 본문은 자동 로드되지 않으므로 아래 절차에서 지정한 파일을 직접 읽는다.

## 세션 규칙

1. 시작할 때 `PLAN.md`, `BACKLOG.md`, `PROGRESS.md`와 업무 원본을 읽고 현재 상태를 보고한다. 차단 해소 근거가 있으면 사용자 확인 후 PLAN에 올린다. 지난달 이전 기록은 보관 후보로만 보고한다.
2. 원본의 일정·담당과 큐가 다르면 원본을 따르고 차이를 알린다. 작업 직전 PLAN의 대기 항목을 `[~] (도구/담당)`로 잡고 PROGRESS의 Active 표에 시작 시각을 쓴다. 이미 잡힌 항목과 다른 세션이 편집 중인 파일은 피한다.
3. 검증에 실패하면 `[!]`와 근거를 남긴다. 외부 의존성이 생기면 BACKLOG로 옮겨 해소 조건·책임 주체를 적고 PROGRESS에 이동을 기록한다.
4. 공유 문서는 저장 직전에 다시 읽고 동시 변경을 보존한다. 완료 시 검증 결과·사용한 스킬/역할·다음 작업을 PROGRESS에 기록한 후 PLAN에서 해당 줄을 삭제하고 Active를 정리한다.
5. 구현 전에 `.agents/references/project-conventions.md`, 용어 해석 시 `.agents/references/CONTEXT.md`, 정리 전에는 `.agents/references/safe-cleanup-strategy.md`를 읽는다. 스킬 경로와 의존 관계는 `.agents/references/skill-cross-reference.md`에서 확인한다.
6. 하위 에이전트는 사용자나 프로젝트 지침·스킬이 명시한 경우에만 최대 3개까지 동시에 쓴다. 독립 정리 감사는 아래 읽기 전용 실행 방식을 따른다.

## 요청별 스킬·역할

| 요청 | 호출 또는 위임 조건 |
| --- | --- |
| 현황, 차단, 다음 작업 | `$status` |
| 계획 항목 순차 처리 | `$auto-work` (셋업 확인 시 `--max-tasks 1`) |
| 완료 기준·변경 검증 | `$verify-implementation` |
| 스킬 호출 누락, 역할 유지보수 | `$manage-skills` |
| 이전 달 기록 확인·보관 | `$archive-progress` |
| 미사용 코드 정리 | `$cleanup-deadcode` |
| 고아 파일·중복 파일 정리 | `$cleanup-files` |
| 동작을 보존하는 구조 변경 | `$refactor-safe` |
| 수용 기준을 정해야 하는 작업 | `$clarify-requirements` |
| 실패하는 테스트부터 기능 구현 | `$tdd` |
| 재현되는 오동작 진단 | `$diagnose-bug` |
| 정리·기술부채·PR 전 독립 감사 요청 | `.codex/agents/cleanup-auditor.toml`의 지시문과 감사 범위를 `codex exec --sandbox read-only --ephemeral` 세션에 전달한다. |

## 변경 이력

| 날짜 | 변경 내용 | 대상 | 사유 |
| --- | --- | --- | --- |
| 2026-12-11 | 업무 원본과 실행 명령 연결, 기본 스킬과 감사 역할 등록 | 프로젝트 작업 지침 | 비대화 셋업 |
