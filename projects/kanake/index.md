---
title: 강화학습 기반 뱀로봇 주행 제어 (석사 연구)
nav: 뱀로봇 강화학습 제어
org: 한국원자력연구원 · UST 석사 학위논문
thumb: kaeri-snake.jpg
summary: 16관절 뱀로봇이 정현파 보행의 진폭과 위상을 강화학습으로 조절하도록 하여, 속도 명령 추종과 미로 경로 주행(평균 ATE 6.0–6.6 cm)을 구현했습니다. 학위논문과 국제 학회 발표 2건으로 이어졌습니다.
tags: Isaac Lab, Isaac Sim, 강화학습, PPO, ROS 2, 도메인 무작위화, A*
toc: true
---

!!! summary "연구 소개"
    한국원자력연구원의 16관절 뱀로봇 **KAERI-SNAKE IV**를 강화학습으로 제어한 석사 연구입니다. 정책이 관절 각도를 직접 출력하는 대신, **정현파 보행의 관절별 진폭과 위상 방향만 결정하도록** 설계한 것이 핵심입니다. 이를 통해 탐색 공간을 줄여 학습을 안정시키고, 미분방정식(CPG) 없이 명령에 즉시 반응하도록 했습니다. 이 연구로 석사 학위논문을 작성했고, 국제 학회에서 두 차례 발표했습니다.

![KAERI-SNAKE IV](assets/kaeri-snake.jpg)
*KAERI-SNAKE IV. Yaw·Pitch 관절이 번갈아 배치된 16자유도, 길이 760 mm*

## 개요

| 항목 | 내용 |
|---|---|
| 기간 | 2024.03 – 2025.12 |
| 구성 | 개인 연구 |
| 학위논문 | 「심층 강화학습을 통한 뱀 로봇 주기적 이동 파라미터 최적화 제어」, UST 인공지능 전공, 2026.02 |
| 발표 | UR 2025 포스터 (초기 end-to-end 정책), ICCAS 2025 구두 발표 (정현파 정책의 Sim-to-Real) |

### 연구 배경

관절 각도를 직접 출력하는 강화학습은 탐색 공간이 지나치게 커서, 바퀴가 없는 3차원 뱀로봇에서는 몸이 떨리거나 파형이 무너지기 쉽습니다. CPG 기반 방식은 파형이 매끄럽지만 미분방정식의 과도 응답 때문에 명령 반영이 늦어집니다. 그래서 정현파 구조는 유지하면서 **관절별 진폭 16개와 위상 방향 2개, 총 18개의 값**만 정책이 고르도록 설계했습니다.

## 맡은 역할

- **보행 패턴 구현과 실물 실험:** 사인파와 CPG 기반 보행 6종(측면 굴림, 사이드와인딩, 직진, 슬리더링 등)을 ROS 2 노드로 구현하여 실물 로봇에서 실행했습니다.
- **시뮬레이션 보정:** 실물 사이드와인딩 실험(6세트 × 5회)과 비교하며 Isaac Sim의 질량, 마찰, 충돌 메시를 조정했습니다. 그 결과 최종 위치 평균 오차를 머리 24.5 mm, 꼬리 48.9 mm 수준으로 맞췄습니다.
- **강화학습 설계:** Isaac Lab에서 4096개 환경을 병렬로 PPO 학습했습니다. 행동 공간, 관측(명령, 관절 상태, 머리 IMU), 보상 함수(몸 전체 평균 속도의 방향·크기, 자세, 행동 변화 억제), 도메인 무작위화를 설계했습니다.
- **경로 주행:** 위치 추종 정책에 A* 전역 경로 계획(안전 마진, 벽 거리 비용, 경로 단순화)과 웨이포인트 전환 로직을 결합했습니다.
- **실물 적용:** 학습한 정책을 TorchScript/ONNX로 변환하고, ROS 2 정책 실행 노드를 만들어 실물 로봇에서 실행했습니다.

<div class="gallery">
<figure><img src="assets/parallel-envs.jpg" alt="Isaac Lab 병렬 학습 환경"><figcaption>Isaac Lab 4096개 환경 병렬 학습</figcaption></figure>
<figure><img src="assets/real-sidewinding.jpg" alt="실물 사이드와인딩 실험"><figcaption>시뮬레이션 보정을 위한 실물 사이드와인딩 실험</figcaption></figure>
</div>

## 주요 성과

| 항목 | 결과 |
|---|---|
| 학습된 주행 전략 | ±90° 이내 방향 전환은 **진폭 비대칭**으로 부드럽게, 역방향 전환은 **위상 반전**으로 즉시 수행 |
| U자형 통로 수동 조종 | 조이스틱 명령으로 2분 이상 끊김 없이 주행, 벽과 접촉해도 정책이 안정적으로 유지 |
| 미로 경로 추종 (개방 구간) | 평균 **ATE 6.6 cm** / RMSE 7.7 cm |
| 미로 경로 추종 (협소 통로) | 평균 **ATE 6.0 cm** / RMSE 6.85 cm |
| 학습 효율 | 4096개 환경, 10,000회 반복, 약 5시간 (RTX 4070 Super) |
| Sim-to-Real | 이전 버전의 정현파 정책을 추가 튜닝 없이 실물 16자유도 뱀로봇에 적용 (ICCAS 2025) |

경로 추종 결과는 시뮬레이션에서 측정한 값입니다.

<div class="gallery">
<figure><img src="assets/uturn-run.jpg" alt="U자형 통로 주행"><figcaption>U자형 통로를 조이스틱 명령으로 주행하는 모습</figcaption></figure>
<figure><img src="assets/target2-path.png" alt="협소 통로 경로 추종 결과"><figcaption>협소 통로를 포함한 미로 경로 추종 (계획 경로와 실제 궤적)</figcaption></figure>
</div>

## 문제 해결 과정

!!! issue "주파수를 학습시키면 파형이 무너지는 문제"
    **문제** 정책이 주파수와 위상을 매 제어 주기(40 Hz)마다 바꾸자 정현파가 끊기고 추진력이 떨어져 학습이 수렴하지 않았습니다.

    **원인** 주파수가 매번 바뀌면 같은 시점에서도 위상이 급변해 관절 명령이 불연속이 됩니다.

    **해결** 주파수는 고정하고 위상은 ±π/4 두 값으로 단순화해, 정책이 진폭과 위상 방향만 결정하도록 행동 공간을 재설계했습니다.

!!! issue "한 부위의 속도로는 전진을 판단할 수 없는 문제"
    **문제** 머리의 속도로 보상을 주면, 잘 전진하는 중에도 순간 속도 방향이 좌우로 크게 흔들렸습니다.

    **원인** 파동 운동에서는 몸의 각 부분이 좌우로 크게 움직이고, 몸 전체로 보아야 앞으로 나아갑니다.

    **해결** 몸체 17개 링크의 질량 중심 속도를 평균하여 속도 방향과 크기 보상을 계산하도록 바꿨습니다.

!!! issue "실물 로봇에 학습 관측 일부가 없는 문제"
    **문제** 학습 환경에서는 몸체의 각속도와 자세를 관측으로 썼지만, 실물에서는 이 값을 얻을 수 없었습니다.

    **원인** 실물 로봇에는 정책에 입력할 수 있는 IMU 값이 없었습니다.

    **해결** 실물 적용용 정책은 각속도와 자세를 제외한 관측(명령, 관절 토크·속도·위치, 직전 행동)만으로 별도로 학습했습니다.

## 자세한 기록

연구 과정 전체는 연구 노트에 정리해 두었습니다.

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/index.html">연구 개요<span>연구 흐름, 결과, 사용 알고리즘</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/02-sim-calibration.html">시뮬레이션 보정<span>실물 실험과의 비교</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/04-rl-velocity.html">속도 명령 추종 학습<span>행동 공간과 보상 설계</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/05-rl-navigation.html">위치 추종과 A* 경로 계획<span>웨이포인트 내비게이션</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/06-path-experiments.html">경로 추종 실험<span>U자형 통로, 미로 ATE</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/07-policy-deploy.html">실물 정책 실행<span>ROS 2 정책 노드</span></a></li>
</ul>
