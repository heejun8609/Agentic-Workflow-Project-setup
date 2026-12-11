# Agentic Workflow Project Setup

AI 코딩 에이전트가 프로젝트 규칙을 지키며 일하도록 작업 환경을 셋업하는 가이드입니다. 어느 도구판이든 다음을 만듭니다.

- 프로젝트 지침 파일 (도구마다 이름이 다름)
- **PLAN.md / PROGRESS.md / BACKLOG.md** 작업 관리 체계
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
| 검토 역할 | `.claude/agents/*.md` | `.kiro/agents/*.md` | 하위 에이전트, `.codex/agents/*.toml`, 읽기 전용 `codex exec` |
| 모델 분담 워크플로우 | — | `.kiro/workflows/*.workflow.json` (선택 Phase 9) | — |
| 진행 기록 보관 | `.claude/progress/` | `.kiro/progress/` | 기존 위치를 따르거나 새로 정함 |

## 유지보수 규칙

- 실행 프롬프트는 자기 폴더 밖의 파일에 기대지 않습니다. 공통 내용이라도 각 판에 들어 있어야 합니다. 에이전트가 링크 하나만 받거나 파일을 첨부받아 쓰기 때문입니다.
- 공통 규칙(작업 관리 방식, auto-work 안전장치, 스킬·에이전트 품질 기준)을 바꾸면 세 판을 모두 확인합니다. 한 판에만 반영하면 이유를 커밋 메시지에 적습니다.
- 도구 동작을 확인한 버전은 각 사용 설명서에 적습니다.

## 판별 차이 (2026-12-11 기준)

Kiro판에서 먼저 보완한 다음 내용은 아직 Claude Code판에 없습니다.

- 분석·문서형 프로젝트 경로와 [`kiro/templates/`](kiro/templates/) (기준선 검사 스킬, 읽기 전용 검토 에이전트, 문서 검토형 레시피)
- 사용 설명서의 "처음 쓰는 경우" 안내
- 예시 `PROGRESS.md` (Claude Code판 사용 설명서의 예시 링크가 가리키지만 파일이 없음)

## 이전 브랜치

도구별 판은 원래 브랜치로 나눠 관리했습니다(`main` = Claude Code, `kiro`, `codex/project-setup`). 2026-12-11부터 이 `main`의 폴더로 관리합니다. `kiro`·`codex/project-setup` 브랜치의 커밋 기록은 `main`에 병합돼 있습니다. 두 브랜치는 옮긴 곳 안내만 넣고 더 고치지 않습니다.
