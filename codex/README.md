# Codex 프로젝트 셋업

이 브랜치를 Codex에 공유하면 현재 열린 프로젝트에 작업 지침, 계획 문서, 반복 작업 스킬을 구성하고 첫 작업 한 건으로 검증할 수 있습니다. 동작은 Codex CLI 0.177.1(2026-12)에서 확인했습니다.

## 시작하기

셋업할 프로젝트의 **루트 폴더**에서 Codex를 열고 아래 요청을 보내세요. Codex는 시작 폴더부터 Git 루트까지의 AGENTS.md와 스킬만 읽습니다. Git 작업 트리가 아닌 폴더에서는 시작 폴더의 것만 읽으므로, 하위 폴더에서 시작하면 루트의 지침과 스킬이 빠집니다.

```text
https://github.com/heejun8609/Agentic-Workflow-Project-setup/tree/codex/project-setup
이 브랜치의 CODEX_PROJECT_SETUP_PROMPT.md를 읽고 현재 열린 프로젝트에 적용해줘. 기존 규칙과 진행 기록을 보존하고, 셋업 검증 한 건까지 실행한 뒤 결과를 알려줘.
```

빈 폴더라면 프로젝트 목표를 한 문장 덧붙이세요. 링크를 열지 못하면 원문 주소(`https://raw.githubusercontent.com/heejun8609/Agentic-Workflow-Project-setup/codex/project-setup/CODEX_PROJECT_SETUP_PROMPT.md`)를 대신 주세요. 네트워크가 막힌 환경에서는 [실행 프롬프트](./CODEX_PROJECT_SETUP_PROMPT.md)를 내려받아 대상 프로젝트 세션에 첨부하고 같은 요청을 보내세요.

## 셋업 후 확인

셋업을 마치면 프로젝트 루트에서 **새 세션**을 열고 `/skills`로 스킬 목록을 확인하세요. 셋업한 세션에는 새 스킬이 목록에 없을 수 있습니다.

| 요청 | 확인할 결과 |
| --- | --- |
| `$status` 또는 "현재 작업 현황을 알려줘" | 실제 계획에 있는 담당자, 차단 사유, 다음 작업 |
| `$auto-work` 또는 "계획에서 실행 가능한 작업 한 건을 진행해줘" | 담당 표시, 작업 결과, 완료 기준 검증, 진행 기록 |
| `$verify-implementation` 또는 "이번 변경을 검증해줘" | 변경 요구사항별 검증 근거와 미실행 사유 |

`/status`는 Codex 내장 명령이라 세션 설정과 토큰 사용량을 보여 줍니다. 셋업으로 만든 현황 스킬은 `$status`로 부르세요.

새 프로젝트에서는 AGENTS.md, PLAN.md, BACKLOG.md, PROGRESS.md와 프로젝트 스킬 세 개를 구성합니다. 기존 프로젝트에서는 같은 역할의 파일을 재사용하므로 최종 보고에 나온 실제 경로를 확인하세요.

## main(Claude Code판)과 다른 점

| Claude Code판 | Codex판 | 비고 |
| --- | --- | --- |
| CLAUDE.md, `@파일` import | AGENTS.md | Codex는 import와 링크를 펼치지 않습니다. 꼭 읽을 파일은 지시문으로 적습니다. 프로젝트 지침 합계 32 KiB를 넘으면 잘립니다 |
| `.claude/skills/<이름>/SKILL.md` | `.agents/skills/<이름>/SKILL.md` | frontmatter 허용 키는 `name`, `description`, `license`, `allowed-tools`, `metadata`입니다 |
| `/스킬 이름` | `$스킬 이름`, `/skills` | 시작 목록에는 스킬 이름만 보일 수 있어, AGENTS.md에 요청별 스킬 표를 둡니다 |
| `.claude/agents/*.md` | 하위 에이전트, `.codex/agents/*.toml`, `codex exec --sandbox read-only` | 하위 에이전트는 명시적으로 요청할 때만 만들어지고 같은 폴더에 쓸 수 있습니다. 쓰기를 막으려면 읽기 전용 별도 세션을 씁니다 |
| 기본 스킬 세트(정리·TDD·리팩토링 포함) | 기본 세 개 + 조건부 선택 스킬 | 확인된 반복 작업에 맞춰 추가합니다 |

## 문제 해결

| 증상 | 확인할 것 |
| --- | --- |
| `/skills`에 스킬이 없다 | 프로젝트 루트에서 새 세션을 열었는지, 스킬이 `.agents/skills/<이름>/SKILL.md`에 있는지, 폴더 이름과 `name`이 같은지 확인하세요 |
| AGENTS.md 규칙을 따르지 않는다 | 하위 폴더에서 시작했는지, Git 작업 트리가 아닌지, 지침이 32 KiB를 넘는지 확인하세요. `codex debug prompt-input`으로 실제로 읽힌 지침과 스킬 목록을 볼 수 있습니다(모델 호출 없음) |
| 기존 CLAUDE.md·`.kiro/` 규칙을 따르지 않는다 | Codex는 이 파일들을 읽지 않습니다. AGENTS.md에 원본을 읽으라는 지시가 있는지 확인하세요 |
| `codex exec`가 실행되지 않는다 | Git 작업 트리가 아니면 `--skip-git-repo-check`를 붙이세요 |
| `.codex/agents/`의 역할이 적용되지 않는다 | 역할 파일에 `name`, `description`, `developer_instructions`가 모두 있는지 확인하세요. 프로젝트 `.codex/config.toml`은 신뢰한 프로젝트에서만 적용되므로 신뢰 설정도 확인하세요 |

## 다른 도구판

이 브랜치에는 Codex 셋업에 쓰는 파일만 둡니다. Claude Code판(`CLAUDE_CODE_PROJECT_SETUP_PROMPT.md`, 예시 `examples/bmw-ml-dataset/`)은 [main](https://github.com/heejun8609/Agentic-Workflow-Project-setup/tree/main) 브랜치에, Kiro판은 [kiro](https://github.com/heejun8609/Agentic-Workflow-Project-setup/tree/kiro) 브랜치에 있습니다.
