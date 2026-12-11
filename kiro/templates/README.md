# templates/

`KIRO_PROJECT_SETUP_PROMPT.md`에서 가리키는 범용 템플릿입니다. 프로젝트의 `.kiro/` 아래 같은 경로로 복사한 뒤 `{…}` 자리를 프로젝트 값으로 바꿔 씁니다.

| 템플릿 | 복사할 위치 | 관련 Phase | 쓰는 경우 |
|--------|------------|-----------|----------|
| `skills/verify-baseline-integrity/` | `.kiro/skills/verify-baseline-integrity/` | Phase 7 (4번) | Git이 아닌 작업 폴더, 특정 시점 소스를 기준으로 행 번호를 인용하는 분석 작업 |
| `agents/doc-reviewer.md` | `.kiro/agents/doc-reviewer.md` | Phase 4 분석·문서형, Phase 9 변형 | 분석 문서를 소스와 대조해 독립 검토 (`tools: ["read"]`만) |
| `workflows/doc-section-review.workflow.json` | `.kiro/workflows/doc-section-review.workflow.json` | Phase 9 변형 | 분석서 섹션을 작성 → 다른 모델로 검증 → 판단·반영 |

## 사용 순서

1. 복사 후 `{…}` 자리를 바꾸고, 스킬·에이전트의 `## 참조` 경로가 실제로 있는지 `ls`로 확인합니다
2. 기준선 스킬은 처음 한 번 `baseline.py create`로 manifest를 만듭니다 (사용자 승인 후)
3. 레시피의 `modelId`를 `/model`로 확인한 값으로 바꾸고, Kiro 채팅에서 `validate_workflow`로 검사합니다
   레시피 최상위의 `"effortLevel": "high"`는 검증을 포함한 모든 단계의 기본 추론 강도입니다. 특정 단계만 다르게 하려면 그 단계에 `effortLevel`을 지정합니다.
4. 레시피는 `doc-reviewer` 에이전트를 검증 단계에 씁니다. 에이전트를 먼저 복사해야 합니다

## 주의

- `baseline.py`는 표준 라이브러리만 씁니다 (Python 3.9+). 실행 환경이 갖춰지지 않은 PC에서도 돕니다
- `doc-reviewer`는 `tools: ["read"]`만 씁니다. 셸이 없어 파일을 쓸 수 없고 스크립트도 실행하지 않습니다. 인용 행 존재·기준선 같은 스크립트 검사는 레시피의 draft·triage 단계가 실행합니다. `shell`을 주고 금지 명령 목록으로 막는 방식은 리다이렉트·`tee`·`sed -i` 같은 쓰기 수단을 다 막지 못하므로 쓰지 않습니다
- Markdown 에이전트 파일은 Kiro IDE와 CLI V3가 읽습니다. CLI 2.x는 JSON 파일만 읽습니다
- 레시피의 기본 모델(`claude-opus-5.5`, `gpt-6.2-astra`)은 예시입니다. GPT 6.2 Astra는 Kiro Enterprise Preview 모델이라 접근이 제한되고 비용 배수가 큽니다 (Phase 9 핵심 원칙 참고)
