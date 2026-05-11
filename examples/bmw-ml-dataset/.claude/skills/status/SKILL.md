---
name: status
description: 프로젝트 현황 대시보드를 표시합니다 — PLAN.md 진행률, 데이터셋 상태, 최근 세션 요약을 보여줍니다. 세션 시작 시 사용합니다.
argument-hint: "[선택사항: --detail]"
allowed-tools: Read, Glob, Bash
---

# 프로젝트 현황 대시보드

프로젝트의 전체 상태를 요약하여 보여줍니다.

## 실행 시점

- 새 세션을 시작할 때
- 작업 전환 전 현재 상태를 확인할 때
- 팀원에게 진행 상황을 공유할 때

## 참조

| File | Purpose |
|------|---------|
| `PLAN.md` | 미완료 작업 계획 및 진행 상태 (`[ ]`/`[~]`/`[!]`만 존재) |
| `PROGRESS.md` | 당월 세션별 작업 기록 |
| `.claude/progress/` | 과거 월 archive (누적 완료 작업 집계용) |
| `CLAUDE.md` | 프로젝트 개요 및 규칙 |
| `data/final/` | 최종 데이터셋 디렉토리 |

## 워크플로우

### Step 1: PLAN.md 파싱

PLAN.md를 읽어 우선순위별 **미완료 작업 수**와 잠금/블로커 상태를 집계합니다.
- `[ ]` 대기, `[~]` 진행중, `[!]` 블로커 카운트
- 완료(`[x]`)는 PLAN.md에 존재하지 않음 — 완료 이력은 PROGRESS.md/.claude/progress/에서 집계

### Step 2: 데이터셋 상태 확인

```bash
ls -la data/final/ 2>/dev/null || echo "데이터셋 없음"
```

### Step 3: 세션 요약 + archive 점검

- PROGRESS.md의 당월 세션 entries를 가져옵니다.
- 당월 이외 entries가 발견되면 `/archive-progress` 사용을 제안합니다.
- 누적 완료 작업 수: PROGRESS.md + `.claude/progress/*.md` 의 세션 수 합산.

### Step 4: 대시보드 출력

모든 정보를 종합하여 대시보드를 출력합니다.

## 결과 출력

```markdown
## 📊 BMW ML Dataset — 프로젝트 현황

### 미완료 작업 (PLAN.md)
| 우선순위 | 대기 [ ] | 진행중 [~] | 블로커 [!] | 합계 |
|---------|---------|------------|-----------|------|
| P0 | 3 | 0 | 0 | 3 |
| P1 | 5 | 0 | 0 | 5 |
| P2 | 2 | 0 | 0 | 2 |

### 누적 완료 (PROGRESS)
- 당월(2026-05): 2개 세션
- 과거: 3개 세션 (`.claude/progress/2025-03.md`)
- archive 후보: 없음 ✅

### 데이터셋
- **최종 파일**: dataset_v3.parquet (49,360 샘플)
- **마지막 갱신**: 2026-05-08

### 최근 세션
- **세션 #5** (2026-05-10): PROGRESS.md 월별 archive 도입

### 다음 권장 작업
→ P0: 데이터 증강 모듈 구현 (`src/augment/`)
```

## 예외사항

다음은 **문제가 아닙니다**:

1. **PLAN.md가 없는 초기 상태** — 프로젝트 셋업 전에는 "PLAN.md 미생성" 메시지만 출력합니다.
2. **data/final/ 디렉토리가 비어있는 경우** — 파이프라인 미실행 상태이며, `/pipeline` 실행을 권장합니다.
