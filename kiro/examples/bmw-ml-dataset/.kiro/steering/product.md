---
inclusion: always
---

# Product — BMW ML Dataset

## Project Overview

BMW 차량 진단 데이터를 활용한 ML 학습용 데이터셋 생성 파이프라인. Python 기반으로 원본 데이터 수집, 전처리, 증강, 검증을 자동화하여 고품질 학습 데이터를 생산한다.

- **Target**: 차량 고장 예측 모델 학습용 데이터셋 (50K+ 샘플)

## Core Concepts

| 용어 | 설명 |
|------|------|
| **DTC** | Diagnostic Trouble Code — 차량 고장 코드 |
| **슬롯** | 데이터셋의 피처 카테고리 (sensor, dtc, mileage 등) |
| **증강 비율** | 원본 대비 증강 데이터 비율 (기본 3x) |
| **커버리지** | 전체 슬롯 중 유효 데이터가 있는 슬롯 비율 |

> 전체 도메인 용어·약어·파이프라인 흐름은 `.kiro/steering/CONTEXT.md`(도메인 용어집, 채팅에서 `#CONTEXT`)를 단일 출처로 참조한다.
