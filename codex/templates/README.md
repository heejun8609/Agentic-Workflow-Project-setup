# templates/

`CODEX_PROJECT_SETUP_PROMPT.md`에서 가리키는 범용 템플릿입니다. 이 폴더의 파일만 대상 프로젝트의 같은 경로로 복사한 뒤 `{…}` 자리를 프로젝트 값으로 바꿔 씁니다. 셋업 지침 파일은 복사하지 않습니다.

| 템플릿 | 복사할 위치 | 관련 Phase | 쓰는 경우 |
|--------|------------|-----------|----------|
| `USER_TASKS.md` | 프로젝트 루트 `USER_TASKS.md` | Phase 2 | 모든 프로젝트. 사용자만 할 수 있는 일(발송·승인·로그인·회의·판정)을 AI 작업과 나눠 둠 |
| `REQUESTS.md` | 프로젝트 루트 `REQUESTS.md` (기존 관리 문서가 있으면 그 위치) | Phase 2 (선택) | 다른 사람에게 자료·회신을 받아야 하는 프로젝트 |
| `skills/user-tasks/` | `.agents/skills/user-tasks/` | Phase 5 Part E | 모든 프로젝트 |
| `skills/track-request/` | `.agents/skills/track-request/` | Phase 5 Part E (선택) | REQUESTS.md를 쓰는 프로젝트 |
| `skills/draft-message/` | `.agents/skills/draft-message/` | Phase 5 Part E (선택) | 담당자에게 요청·보고 메시지를 자주 쓰는 프로젝트 |

## 사용 순서

1. 복사한 뒤 `{메시지 초안 폴더}` 같은 자리를 프로젝트 값으로 바꾸고, 스킬의 `## 참조` 경로가 실제로 있는지 `ls`로 확인합니다
2. REQUESTS.md를 쓰지 않으면 `user-tasks`의 REQUESTS 행과 `--requests` 인자를 지웁니다
3. 기존 관리 문서(요청 목록, 할 일 목록)가 있으면 템플릿으로 바꾸지 않고, 그 문서의 열 이름을 템플릿 열 이름에 맞출 수 있는지 먼저 봅니다. 스크립트는 열 이름으로 표를 찾습니다
4. AGENTS.md "요청별 스킬·역할" 표에 요청 표현을 더합니다 (예: "내 할 일, 끝났어" → `$user-tasks`, "보냈어, 회신 왔어" → `$track-request`). 템플릿 description은 짧게 두었습니다
5. 검사를 한 번 돌려 PASS인지 확인합니다

```bash
python3 .agents/skills/user-tasks/scripts/user_tasks.py check --requests REQUESTS.md
python3 .agents/skills/track-request/scripts/check_requests.py REQUESTS.md
```

## 주의

- `.agents/`는 `workspace-write` 샌드박스에서도 쓰기가 막히는 보호 경로입니다. 대화형 세션에서 복사 명령을 승인하거나, 비대화 실행이면 패치 파일로 남깁니다 (실행 프롬프트 "사용법")
- 두 스크립트는 표준 라이브러리만 씁니다 (Python 3.9+). 표는 머리글 열 이름(`ID`·`할 일`·`기한`, `묶음`·`메시지`·`상태`)으로 찾으므로 열 이름을 바꾸지 않습니다
- REQUESTS.md의 상태 값(초안·발송·보류·일부 회신·회신·해소)과 `## ` 제목에 "해소"가 들어간 해소 절은 스크립트 규칙입니다. 값을 바꾸려면 스크립트도 함께 고칩니다
- 날짜는 `M/D` 또는 `YYYY-MM-DD`로 씁니다. `M/D`는 오늘과 가장 가까운 해로 읽습니다
- 스크립트는 다른 도구판 `templates/`의 같은 이름 스크립트와 같은 파일입니다. 고치면 모든 판을 함께 고칩니다
