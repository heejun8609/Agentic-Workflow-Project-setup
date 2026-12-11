# BACKLOG.md — BMW ML Dataset

> 외부 의존성, 승인 대기, 외부 자원 부족 등으로 **즉시 진행 불가능한** 작업 목록
> Unblock trigger가 충족되면 사용자 승인 후 PLAN.md로 승격

## 운영 규칙

- 항목 ID 체계: `[BL-NN]` (BL = Backlog, 두 자리 일련번호)
- 각 항목 필수 메타: **Blocker** / **Unblock trigger** / **Owner** / **Linked PLAN section**
- 우선순위는 의존성 해소 시점에 책정 (추정 우선순위는 `(예상: P1)` 형태로 병기)
- 자동 승격 금지 — Unblock trigger 충족 증거 확인 후 사용자 승인을 거쳐야 PLAN.md로 이동

---

## 외부 승인/액세스 대기

### [BL-01] BMW 실차 데이터 정식 액세스

- **Blocker**: BMW IT 보안팀 API 키 발급 승인 대기 (보안 심사 진행 중)
- **Unblock trigger**: 액세스 키 발급 완료 + VPN 설정 가이드 수령
- **Owner**: @morris
- **Linked PLAN section**: P0 (해소 시 즉시 승격 — 데이터 수집 파이프라인을 모킹 데이터에서 실차 데이터로 전환)

### [BL-02] DVC remote 스토리지 셋업

- **Blocker**: 사내 S3 버킷 IAM 권한 발급 대기 (DevOps팀 티켓 #INFRA-1284)
- **Unblock trigger**: 버킷 ARN + 액세스 키 수령 + `dvc remote add` 검증 완료
- **Owner**: @morris
- **Linked PLAN section**: P1 (해소 시 P1의 "DVC 파이프라인 설정" 항목과 연계 진행)

---

## 외부 팀 협업 의존

### [BL-03] 운영 환경 데이터셋 서빙 API

- **Blocker**: 인프라팀 GPU 서버 할당 일정 미확정 (2026 Q3 예정)
- **Unblock trigger**: 서버 호스트명 + 배포 파이프라인 권한 수령
- **Owner**: @infra-team
- **Linked PLAN section**: P2 (예상: P1로 승격 가능 — 모델팀 요구 시점에 따라)

### [BL-04] 모델 학습 파이프라인 통합

- **Blocker**: ML팀 모델 아키텍처 v2 확정 대기 (현재 v1 검토 중)
- **Unblock trigger**: 모델 입력 스펙 (피처 목록 + 정규화 방식) 문서 수령
- **Owner**: @ml-team
- **Linked PLAN section**: P2

---

## CI/CD 인프라 의존

### [BL-05] GitHub Actions self-hosted runner

- **Blocker**: 사내 보안 정책상 public runner 사용 불가, self-hosted runner 발급 대기
- **Unblock trigger**: runner 등록 토큰 수령 + 네트워크 ACL 승인
- **Owner**: @devops-team
- **Linked PLAN section**: P1 (해소 시 P1의 "CI/CD 파이프라인 구축" 항목과 연계)

---

## 승격 절차

1. Unblock trigger 충족 증거 확보 (스크린샷, 티켓 링크, 이메일 등)
2. `manage-skills` 또는 세션 시작 시 자동 점검으로 후보 식별
3. 사용자에게 승격 여부 확인
4. 승인 시 PLAN.md의 Linked PLAN section으로 이동, BACKLOG.md에서 제거
5. PROGRESS.md에 승격 사실 기록 (날짜, BL ID, 이동 위치)
