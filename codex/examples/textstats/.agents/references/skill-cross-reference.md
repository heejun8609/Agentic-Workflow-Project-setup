# 요청별 경로와 의존 관계

아래 경로는 저장소 루트 기준이다. 검증 오케스트레이터는 표 순서에서 자신을 제외한 `verify-*`만 호출한다. 정리는 명시 요청 또는 감사 결과로 시작한다.

| 호출/역할 | 파일 | 읽거나 넘기는 대상 |
| --- | --- | --- |
| `$status` | `.agents/skills/status/SKILL.md` | PLAN·BACKLOG·PROGRESS, 업무 원본 |
| `$auto-work` | `.agents/skills/auto-work/SKILL.md` | status → 모호하면 clarify-requirements → 수행 → verify-implementation |
| `$verify-implementation` | `.agents/skills/verify-implementation/SKILL.md` | 수용 기준, 등록된 검증 스킬, unittest와 변경 경로 |
| `$manage-skills` | `.agents/skills/manage-skills/SKILL.md` | 변경·실행 기록 → 기존 절차 점검 → 요청 표와 이 색인 |
| `$archive-progress` | `.agents/skills/archive-progress/SKILL.md` | PROGRESS → 승인한 월의 보관 파일 |
| `$cleanup-deadcode` | `.agents/skills/cleanup-deadcode/SKILL.md` | 감사 후보 → 심벌 사용처·회귀 검사 |
| `$cleanup-files` | `.agents/skills/cleanup-files/SKILL.md` | 감사 후보 → 파일 사용처·import·CLI 점검 |
| `$refactor-safe` | `.agents/skills/refactor-safe/SKILL.md` | 변경 전후 동일한 입력과 테스트 |
| `$clarify-requirements` | `.agents/skills/clarify-requirements/SKILL.md` | 원본 기준과 용어집 → 확인된 수용 기준 |
| `$tdd` | `.agents/skills/tdd/SKILL.md` | 실패 사례 → 최소 구현 → 구조 정리 |
| `$diagnose-bug` | `.agents/skills/diagnose-bug/SKILL.md` | CLI 재현 → 라이브러리 비교 → 회귀 사례 |
| cleanup-auditor | `.codex/agents/cleanup-auditor.toml` | 읽기 전용 조사 → 등급별 후보 → 요청 시 정리 스킬 |

유형별 특화 항목을 채택할 때는 `AGENTS.md`의 호출 표와 이 표를 함께 갱신한다.
