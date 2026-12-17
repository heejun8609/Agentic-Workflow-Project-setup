# templates/

`KIRO_PROJECT_SETUP_PROMPT.md`에서 가리키는 범용 템플릿입니다. 스킬·에이전트·레시피는 프로젝트의 `.kiro/` 아래 같은 경로로, `USER_TASKS.md`·`REQUESTS.md`는 프로젝트 루트로 복사한 뒤 `{…}` 자리를 프로젝트 값으로 바꿔 씁니다.

| 템플릿 | 복사할 위치 | 관련 Phase | 쓰는 경우 |
|--------|------------|-----------|----------|
| `skills/verify-baseline-integrity/` | `.kiro/skills/verify-baseline-integrity/` | Phase 7 (4번) | Git이 아닌 작업 폴더, 특정 시점 소스를 기준으로 행 번호를 인용하는 분석 작업 |
| `agents/doc-reviewer.md` | `.kiro/agents/doc-reviewer.md` | Phase 4 분석·문서형, Phase 9 변형 | 분석 문서를 소스와 대조해 독립 검토 (`tools: ["read"]`만) |
| `workflows/doc-section-review.workflow.json` | `.kiro/workflows/doc-section-review.workflow.json` | Phase 9 변형 | 분석서 섹션을 작성 → 다른 모델로 검증 → 판단·반영 |
| `USER_TASKS.md` | 프로젝트 루트 `USER_TASKS.md` | Phase 2 | 모든 프로젝트. 사용자만 할 수 있는 일(발송·승인·로그인·회의·판정)을 AI 작업과 나눠 둠 |
| `REQUESTS.md` | 프로젝트 루트 `REQUESTS.md` (기존 관리 문서가 있으면 그 위치) | Phase 2 (선택) | 다른 사람에게 자료·회신을 받아야 하는 프로젝트 |
| `skills/user-tasks/` | `.kiro/skills/user-tasks/` | Phase 5 Part E | 모든 프로젝트 |
| `skills/track-request/` | `.kiro/skills/track-request/` | Phase 5 Part E (선택) | REQUESTS.md를 쓰는 프로젝트 |
| `skills/draft-message/` | `.kiro/skills/draft-message/` | Phase 5 Part E (선택) | 담당자에게 요청·보고 메시지를 자주 쓰는 프로젝트 |

## 사용 순서

1. 복사 후 `{…}` 자리를 바꾸고, 스킬·에이전트의 `## 참조` 경로가 실제로 있는지 `ls`로 확인합니다
2. 기준선 스킬은 처음 한 번 `baseline.py create`로 manifest를 만듭니다 (사용자 승인 후)
3. 레시피의 `modelId`를 `/model`로 확인한 값으로 바꾸고, Kiro 채팅에서 `validate_workflow`로 검사합니다
   레시피 최상위의 `"effortLevel": "high"`는 검증을 포함한 모든 단계의 기본 추론 강도입니다. 특정 단계만 다르게 하려면 그 단계에 `effortLevel`을 지정합니다.
4. 레시피는 `doc-reviewer` 에이전트를 검증 단계에 씁니다. 에이전트를 먼저 복사해야 합니다
5. 사람 일 관리 세트(`USER_TASKS.md`, `REQUESTS.md`, `user-tasks`·`track-request`·`draft-message`)는 `{메시지 초안 폴더}` 같은 자리를 바꾸고, REQUESTS.md를 쓰지 않으면 `user-tasks`의 REQUESTS 행과 `--requests` 인자를 지웁니다. 기존 관리 문서(요청 목록, 할 일 목록)가 있으면 템플릿으로 바꾸지 않고, 그 문서의 열 이름을 템플릿 열 이름에 맞출 수 있는지 먼저 봅니다. 복사한 뒤 검사를 한 번 돌려 PASS인지 확인합니다

```bash
python3 .kiro/skills/user-tasks/scripts/user_tasks.py check --requests REQUESTS.md
python3 .kiro/skills/track-request/scripts/check_requests.py REQUESTS.md
```

## 주의

- `baseline.py`는 표준 라이브러리만 씁니다 (Python 3.9+). 실행 환경이 갖춰지지 않은 PC에서도 돕니다
- `doc-reviewer`는 `tools: ["read"]`만 씁니다. 셸이 없어 파일을 쓸 수 없고 스크립트도 실행하지 않습니다. 인용 행 존재·기준선 같은 스크립트 검사는 레시피의 draft·triage 단계가 실행합니다. `shell`을 주고 금지 명령 목록으로 막는 방식은 리다이렉트·`tee`·`sed -i` 같은 쓰기 수단을 다 막지 못하므로 쓰지 않습니다
- Markdown 에이전트 파일은 Kiro IDE와 CLI V3가 읽습니다. CLI 2.x는 JSON 파일만 읽습니다
- 레시피의 기본 모델(`claude-opus-5.5`, `gpt-6.2-astra`)은 예시입니다. GPT 6.2 Astra는 Kiro Enterprise Preview 모델이라 접근이 제한되고 비용 배수가 큽니다 (Phase 9 핵심 원칙 참고)
- `user_tasks.py`·`check_requests.py`도 표준 라이브러리만 씁니다 (Python 3.9+). 표는 머리글 열 이름(`ID`·`할 일`·`기한`, `묶음`·`메시지`·`상태`)으로 찾으므로 열 이름을 바꾸지 않습니다
- REQUESTS.md의 상태 값(초안·발송·보류·일부 회신·회신·해소)과 `## ` 제목에 "해소"가 들어간 해소 절은 스크립트 규칙입니다. 값을 바꾸려면 스크립트도 함께 고칩니다. 날짜는 `M/D` 또는 `YYYY-MM-DD`로 쓰고, `M/D`는 오늘과 가장 가까운 해로 읽습니다
- 사람 일 관리 스킬은 파일을 고치므로 `도구 범위` 줄이 없습니다. 반영은 수정안을 보여 주고 승인 뒤 쓰는 규칙으로 막습니다 (별도 에이전트 없음)
