# Agentic Workflow Project Setup

AI 코딩 에이전트가 프로젝트 규칙을 지키며 일하도록 작업 환경을 셋업하는 가이드입니다. 어느 도구판이든 다음을 만듭니다.

- 프로젝트 지침 파일 (도구마다 이름이 다름)
- **PLAN.md / PROGRESS.md / BACKLOG.md** 작업 관리 체계
- **USER_TASKS.md**: 사용자만 할 수 있는 일(발송·승인·로그인·판정)을 AI 작업과 나눠 관리 (`user-tasks` 스킬). 다른 사람에게 자료·회신을 받으면 **REQUESTS.md** 요청·회신 관리표 (`track-request` 스킬)
- 반복 작업 스킬 (현황 `status`, 자율 작업 `auto-work`, 검증 `verify-implementation` 등)
- 첫 작업 한 건으로 셋업을 확인하는 절차

## 도구 고르기

| 도구 | 폴더 | 실행 프롬프트 | 사용 설명서 |
| --- | --- | --- | --- |
| Claude Code | [`claude-code/`](claude-code/) | [`CLAUDE_CODE_PROJECT_SETUP_PROMPT.md`](claude-code/CLAUDE_CODE_PROJECT_SETUP_PROMPT.md) | [`claude-code/README.md`](claude-code/README.md) |
| Kiro | [`kiro/`](kiro/) | [`KIRO_PROJECT_SETUP_PROMPT.md`](kiro/KIRO_PROJECT_SETUP_PROMPT.md) | [`kiro/README.md`](kiro/README.md) |
| Codex | [`codex/`](codex/) | [`CODEX_PROJECT_SETUP_PROMPT.md`](codex/CODEX_PROJECT_SETUP_PROMPT.md) | [`codex/README.md`](codex/README.md) |

쓰는 도구의 사용 설명서를 열어 그 안내대로 진행하세요. 각 실행 프롬프트는 자기 폴더만으로 완결되므로, 에이전트에게는 해당 폴더 링크나 파일 하나만 주면 됩니다.

가이드를 내려받을 때는 셋업할 프로젝트 폴더 **밖**에 받습니다. 프로젝트 안에 두면 에이전트가 가이드까지 프로젝트 파일로 분석합니다.

```bash
git clone https://github.com/heejun8609/Agentic-Workflow-Project-setup.git ~/agentic-setup-guide
```

## 도구별 대응

| 항목 | Claude Code | Kiro | Codex |
| --- | --- | --- | --- |
| 프로젝트 지침 | `CLAUDE.md` (`@파일` import 가능) | `.kiro/steering/*.md` (`inclusion` 모드) | `AGENTS.md` (import·링크를 펼치지 않음, 합계 32 KiB) |
| 스킬 위치 | `.claude/skills/<이름>/SKILL.md` | `.kiro/skills/<이름>/SKILL.md` | `.agents/skills/<이름>/SKILL.md` |
| 스킬 호출 | `/이름` | `/이름` | `$이름`, 목록은 `/skills` |
| 검토 역할 | `.claude/agents/*.md` | `.kiro/agents/*.md` | `.codex/agents/*.toml` + 하위 에이전트, 읽기 전용 `codex exec` |
| 모델 분담 워크플로우 | — | `.kiro/workflows/*.workflow.json` (선택 Phase 9) | 오케스트레이터 스킬 + `codex exec -m` (선택 Phase 9) |
| 진행 기록 보관 | `.claude/progress/` | `.kiro/progress/` | `.agents/progress/` |
| 범용 템플릿 (사람 일 관리 세트 등) | [`claude-code/templates/`](claude-code/templates/) | [`kiro/templates/`](kiro/templates/) | [`codex/templates/`](codex/templates/) |

## 여러 도구를 함께 쓸 때

한 프로젝트에 두 판 이상을 셋업해 같은 작업 공간에서 함께 쓸 수 있습니다(예: 터미널 여러 개에 도구별 세션을 띄울 때).

- 규칙 원본은 한 곳에 둡니다. 나중에 셋업하는 판은 원본을 불러오거나 가리키고, 그 도구에서만 다른 점만 적습니다. 셋업 요청에 "이 프로젝트는 {다른 도구}와 함께 쓰고, 규칙 원본은 {경로}"를 덧붙이세요.
- PLAN의 담당 표시에 도구 이름을 넣고(`[~] (codex)`), 다른 도구가 잡은 항목과 그 파일은 건드리지 않습니다.

## 유지보수 규칙

- 실행 프롬프트는 자기 폴더 밖의 파일에 기대지 않습니다. 공통 내용이라도 각 판에 들어 있어야 합니다. 에이전트가 링크 하나만 받거나 파일을 첨부받아 쓰기 때문입니다.
- 공통 규칙(작업 관리 방식, 사람 일 관리 세트, auto-work 안전장치, 스킬·에이전트 품질 기준)을 바꾸면 세 판을 모두 확인합니다. 한 판에만 반영하면 이유를 커밋 메시지에 적습니다.
- 도구 동작을 확인한 버전은 각 사용 설명서에 적습니다.
- 템플릿의 검사 스크립트(`user_tasks.py`, `check_requests.py`)는 세 판이 같은 파일입니다. 한 판을 고치면 나머지 두 판에 그대로 복사합니다.
