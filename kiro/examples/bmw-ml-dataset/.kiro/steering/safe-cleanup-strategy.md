---
inclusion: manual
---

# Safe Cleanup Strategy — 안전 우선 정리 전략

죽은 코드/파일 정리와 리팩토링의 단일 진실 원천(Single Source of Truth).
모든 정리 스킬(`cleanup-*`)과 `refactor-safe`, `cleanup-auditor` 에이전트가 이 문서를 참조한다.

## 핵심 원칙

정리의 최대 리스크는 **false positive로 인한 실수 삭제**다. 리플렉션·DI·동적 import·플러그인 진입점·공개 API는 정적 분석으로는 "미사용"처럼 보이지만 런타임에 사용된다. 따라서 **즉시 삭제는 절대 금지**하며, 아래 5단계 모델을 강제한다.

## 5단계 안전 정리 모델

| 단계 | 동작 | 도구 권한 | 산출물 |
|------|------|----------|--------|
| **1. 탐지 (Detect)** | 읽기 전용 스캔 — 미사용 import/함수, 도달 불가 코드, 고아 파일, 빈 폴더 목록화 | Read, Grep, Glob, Bash (수정 없음) | 후보 목록 |
| **2. 분류 (Classify)** | 신뢰도 3등급 부여 | — | 등급별 목록 |
| **3. 격리 (Quarantine)** | 즉시 삭제 ❌ → 정리 후보를 리포트 + PLAN.md 항목으로 제출, 사용자 승인 대기 | — | 승인 요청 |
| **4. 검증 (Verify)** | 제거 적용 **직후** 빌드+테스트 실행 → 전체 PASS여야만 유효 | Bash, Edit | PASS/FAIL |
| **5. 제거 & 보고 (Remove)** | PASS 시 확정, FAIL 시 즉시 git 롤백. PROGRESS.md에 기록 | Edit, Bash | 변경 요약 |

## 신뢰도 등급

| 등급 | 의미 | 처리 |
|------|------|------|
| 🟢 **확실** | 명백히 미사용 (로컬 스코프 미사용 변수, 닫힌 import, 도달 불가 분기) | 사용자 승인 후 제거 |
| 🟡 **의심** | 정적으로 미참조이나 외부 노출 가능성 있음 (모듈 내부 함수, private 헬퍼) | 참조 그래프 재확인 후 개별 승인 |
| 🔴 **보류** | 동적 참조 의심 (진입점, export, config/문자열 참조) | **명시 승인 없이 손대지 않음** |

## 언어별 탐지 도구 매핑

| 언어 | 죽은 코드 | 미사용 의존성 | 비고 |
|------|----------|--------------|------|
| Python | `vulture`, `ruff --select F401,F841`, `deadcode` | `pip-autoremove`, `deptry` | 본 예시 프로젝트 기준 |
| JS/TS | `knip`, `ts-prune`, `eslint no-unused-vars` | `depcheck`, `knip` | 동적 import 주의 |
| Java/Kotlin | IntelliJ inspections, `detekt` | `gradle dependencies` | DI/리플렉션 주의 |
| Go | `staticcheck`, `deadcode` | `go mod tidy` | — |

> 도구가 없으면 `grep`/`Glob` 기반 참조 그래프 추적으로 대체한다.

## 면제 패턴 (정리 대상에서 영구 제외)

1. **생성 산출물** — `data/processed/`, `data/final/`, `dist/`, `build/`, `*.egg-info/` 등은 소스 재생성 대상이므로 직접 삭제하지 않는다 (생성 스크립트를 수정해 재생성).
2. **동적 참조 진입점** — 리플렉션/DI/플러그인 등록/엔트리포인트(`__main__`, CLI 등록, 데코레이터 기반 라우팅)는 정적으로 미참조여도 살아 있다.
3. **공개 API / export** — 패키지 외부에 노출되는 `__all__`, public export는 내부 미사용이어도 보존한다.
4. **테스트 픽스처 / 샘플** — `tests/fixtures/`, 문서용 예제 파일은 참조가 느슨해도 정리 대상이 아니다.
5. **설정·환경 파일** — `configs/`, `.env.example`, CI 워크플로우는 코드에서 직접 import되지 않아도 보존한다.

## 불변 규칙

- 자동 삭제 금지 — 모든 제거는 사용자 승인 후에만.
- 제거 직후 테스트 PASS 확인 필수 — FAIL 시 즉시 롤백.
- 명시적 요청 없이 git commit/push 금지.
- 🔴 보류 등급은 사용자가 명시적으로 승인하지 않는 한 손대지 않는다.
- `--dry-run`은 탐지·분류·리포트까지만 수행하고 어떤 파일도 변경하지 않는다.
