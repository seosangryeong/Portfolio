---
title: 강화학습 기반 뱀로봇 주행 제어 (석사 연구)
nav: 뱀로봇 강화학습 제어
org: 한국원자력연구원 · UST 석사 학위논문
thumb: kaeri-snake.jpg
summary: 16관절 뱀로봇이 정현파 보행의 진폭·위상을 강화학습으로 조절하게 해, 명령 추종과 미로 경로 주행(평균 ATE 6.0–6.6 cm)을 해냈다. 학회 발표 2건과 학위논문.
tags: Isaac Lab, Isaac Sim, 강화학습, PPO, ROS 2, 도메인 무작위화, A*
toc: true
---

!!! summary "한 줄 요약"
    한국원자력연구원의 16관절 뱀로봇 **KAERI-SNAKE IV**를 강화학습으로 제어했다. 핵심은 **정책이 관절 각도를 직접 내지 않고, 정현파 보행의 관절별 진폭과 위상 방향만 고르게 한 것**이다. 탐색 공간이 작아져 학습이 안정적이고, 미분방정식(CPG)이 없어 명령에 바로 반응한다. 이 연구로 석사 학위논문을 썼고 국제 학회에서 두 번 발표했다.

![KAERI-SNAKE IV](assets/kaeri-snake.jpg)
*KAERI-SNAKE IV. Yaw·Pitch 관절이 번갈아 16개, 길이 760 mm.*

## 개요

| 항목 | 내용 |
|---|---|
| 기간 | 2024.03 – 2025.12 |
| 구성 | 개인 연구 |
| 학위논문 | 「심층 강화학습을 통한 뱀 로봇 주기적 이동 파라미터 최적화 제어」, UST 인공지능 전공, 2026.02 |
| 발표 | UR 2025 포스터 (end-to-end 초기 정책), ICCAS 2025 구두 (정현파 정책 Sim-to-Real) |

**왜 정현파 파라미터인가.** 관절 각도를 직접 내는 강화학습은 탐색 공간이 너무 커서 바퀴 없는 3차원 뱀로봇은 떨거나 파형이 무너진다. CPG 기반 방식은 파형은 매끄럽지만 미분방정식의 과도 응답 때문에 명령 반영이 한 박자 늦다. 그래서 정현파 구조는 그대로 두고 **관절별 진폭(16)과 위상 방향(2) = 액션 18개**만 정책이 고르게 했다.

## 맡은 일

- **보행 패턴과 실물 실험**: 사인파·CPG 보행 6종(측면 굴림, 사이드와인딩, 직진, 슬리더링 등)을 ROS 2 노드로 만들어 실물에서 실행.
- **시뮬레이션 보정**: 실물 사이드와인딩 6세트 × 5회 실험과 비교해 Isaac Sim의 질량·마찰·충돌 메시(SDF)를 맞춤. 최종 위치 평균 오차 Head 24.5 mm, Tail 48.9 mm.
- **강화학습 설계**: Isaac Lab 4096 환경 병렬 PPO. 액션 구조, 관측(명령, 관절 상태, 헤드 IMU), 리워드(몸 전체 평균 속도 정렬·속력, 자세, 액션 변화 벌점), 도메인 무작위화 설계.
- **경로 주행**: 위치 추종 정책 + A* 전역 경로(안전 마진, 벽 거리 비용, RDP 단순화) + 웨이포인트 전환.
- **실물 적용**: 학습 정책을 TorchScript/ONNX로 내보내 ROS 2 정책 실행 노드로 실물 로봇에서 실행.

<div class="gallery">
<figure><img src="assets/parallel-envs.jpg" alt="Isaac Lab 병렬 학습 환경"><figcaption>Isaac Lab 4096 환경 병렬 학습</figcaption></figure>
<figure><img src="assets/real-sidewinding.jpg" alt="실물 사이드와인딩 실험"><figcaption>시뮬레이션 보정용 실물 사이드와인딩 실험</figcaption></figure>
</div>

## 주요 성과

| 항목 | 결과 |
|---|---|
| 학습된 전략 | ±90° 안의 방향 전환은 **진폭 비대칭**으로 부드럽게, 역방향은 **위상 반전**으로 즉시 |
| U자형 통로 수동 조종 | 조이스틱 명령으로 2분 넘게 끊김 없이 주행, 벽과 부딪혀도 정책이 무너지지 않음 |
| 미로 경로 추종 (개방 경로) | 평균 **ATE 6.6 cm** / RMSE 7.7 cm |
| 미로 경로 추종 (협소 통로) | 평균 **ATE 6.0 cm** / RMSE 6.85 cm |
| 학습 | 4096 환경, 10,000회 반복, 약 5시간 (RTX 4070 Super) |
| Sim-to-Real | 이전 정현파 정책을 추가 튜닝 없이 실물 16자유도 뱀로봇에 적용 (ICCAS 2025) |

경로 추종 결과는 시뮬레이션 결과다.

<div class="gallery">
<figure><img src="assets/uturn-run.jpg" alt="U자형 통로 주행"><figcaption>U자형 통로를 조이스틱 명령으로 주행</figcaption></figure>
<figure><img src="assets/target2-path.png" alt="협소 통로 경로 추종 결과"><figcaption>협소 통로를 포함한 미로 경로 추종 (계획 경로 vs 질량 중심 궤적)</figcaption></figure>
</div>

## 문제 해결

!!! issue "주파수를 정책에 맡기면 파형이 무너짐"
    **문제** 정책이 주파수와 위상을 40 Hz마다 바꾸자 정현파가 끊기고 추진력이 떨어져 학습이 수렴하지 않았다.

    **원인** 주파수가 매 스텝 바뀌면 같은 시간에서도 위상이 갑자기 튀어 관절 명령이 불연속이 된다.

    **해결** 주파수는 고정하고 위상은 ±π/4 두 값으로 이산화했다. 정책은 진폭과 위상의 부호만 정한다.

!!! issue "한 링크 속도로는 진행을 판단할 수 없음"
    **문제** 머리 속도로 리워드를 주면, 잘 가고 있어도 순간 속도 방향이 좌우로 크게 흔들렸다.

    **원인** 파동 운동에서는 몸의 각 부분이 좌우로 크게 움직이고, 몸 전체로만 앞으로 나간다.

    **해결** 몸체 17개의 질량 중심 속도를 평균해 속도 정렬과 속력 리워드를 계산했다.

!!! issue "실물에는 학습 관측의 일부가 없음"
    **문제** 학습 관측에 차체 각속도와 자세가 있었는데, 실물 노드는 이 값을 만들 수 없었다.

    **원인** 실물 로봇에는 정책에 넣을 IMU 값이 없었다.

    **해결** 실물용 정책은 각속도·자세를 뺀 관측(명령, 관절 토크·속도·위치, 직전 액션 = 69개)으로 따로 학습했다.

## 자세한 기록

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/index.html">연구 개요<span>연구 흐름, 결과, 알고리즘 목록</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/02-sim-calibration.html">시뮬레이션 보정<span>실물 실험 6세트 × 5회와 비교</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/04-rl-velocity.html">속도 명령 추종 학습<span>정현파 파라미터 액션, 리워드 설계</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/05-rl-navigation.html">위치 추종과 A* 경로<span>웨이포인트 네비게이션</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/06-path-experiments.html">경로 추종 실험<span>U자형 통로, 미로 ATE</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/kanake/07-policy-deploy.html">실물 정책 실행<span>ROS 2 정책 노드</span></a></li>
</ul>
