---
title: Teraffe 고소 밸브 조작 모바일 로봇
nav: Teraffe 고소작업로봇
org: 한국원자력연구원 로봇응용연구실 · 인턴연구원
thumb: teraffe-integrated-sim.jpg
summary: 원자력 시설의 높은 곳(최대 3.6 m) 밸브를 조작하는 4륜 고소작업로봇. ROS 2 제어 시스템, 리프트 하드웨어 제어, 비전 밸브 인식, 강화학습 주행을 맡았다.
tags: ROS 2, Isaac Sim, MuJoCo, 강화학습, CAN, RS-485, YOLO, SolidWorks
toc: true
---

!!! summary "한 줄 요약"
    원자력 시설의 높은 곳에 있는 밸브를 사람 대신 조작하는 **4륜 이동형 고소작업로봇**이다. 다리(3단 텔레스코픽 리프트) 4개의 길이를 따로 바꿔 높이 1.7–3.55 m와 차체 수평을 조절하고, 위에 로봇팔을 얹어 작업한다. 나는 **로봇 제어 시스템 전체**와 **텔레스코픽 리프트 구조 설계**를 맡았다.

![Teraffe 통합 운용 시뮬레이션](assets/teraffe-integrated-sim.jpg)
*원자력 시설을 본뜬 Isaac Sim 장면에서 Franka Panda를 얹고 고소 작업을 하는 Teraffe.*

## 개요

| 항목 | 내용 |
|---|---|
| 기간 | 2026.04 – 진행 중 |
| 구성 | 3인 팀 (본인: 제어 시스템 개발, 텔레스코픽 리프트 구조 설계 / 팀원: 서스펜션, 보조 실린더 설계) |
| 로봇 | 질량 약 80–120 kg, 높이 1700–3550 mm, 바퀴 모듈 4개(독립 조향·구동), 3단 텔레스코픽 리프트 4개 |
| 발표 | 2026 한국원자력학회 춘계학술발표회 포스터, KAERI 원자력로봇부 발표 (2026.10) |

**왜 만들었나.** 기존 3륜 옴니휠 고소작업 로봇(TeLoS)은 원자력 시설의 단차와 그레이팅 바닥에서 불안정했고, 위에서 작업할 때 흔들렸으며, 밸브를 돌릴 때의 반력을 버티기 어려웠다. 그래서 바퀴마다 독립 조향·구동을 하는 4륜으로 바꾸고, 다리 4개를 따로 늘여 상부 플랫폼을 수평으로 유지하는 구조로 다시 만들었다.

![하드웨어 설계](assets/teraffe-hw-design.png)
*왼쪽부터 전체 구조, 리프트 상단의 블록 체인 하우징, 체인 블록.*

## 맡은 일

- **ROS 2 제어 시스템 (Isaac Sim)**: 조이스틱 하나로 주행 4가지(애커만 조향, 게걸음, 제자리 회전, 직진)와 2단 다리 높이·틸트를 제어. 차체 기울기를 읽어 다리 길이로 맞추는 **자동 수평**, 1 m 단차 넘기 동작.
- **로봇팔·비전**: Franka Panda IK 제어 3가지(MoveIt 2, roboticstoolbox, ikpy) 비교, 감쇠 최소제곱 조이스틱 직교 좌표 제어. **YOLO + 깊이 + RANSAC 평면**으로 밸브 면과 중심을 찾고, 손잡이 살이 없는 시작점을 골라 원 궤적을 따라 돌리는 동작.
- **자연어 명령**: 로컬 LLM(Ollama gemma3:4b)의 Function Calling으로 "앞다리만 올려줘" 같은 명령을 관절 값으로 바꿈.
- **실물 리프트 하드웨어**: 주 모터 AK80-64(CAN), 보조 모터 Dynamixel(RS-485), 절대 엔코더 AMT212(RS-485) 통신과 상태 UI, 엔코더 리밋 안에서만 움직이는 ROS 2 리프트 제어와 안전 정지.
- **강화학습 주행**: Isaac Lab, MuJoCo Warp(GPU 4096 환경)에서 다리 길이·조향·바퀴를 함께 쓰는 전방향 주행 정책 학습. MuJoCo에서 학습한 계단 정책을 재학습 없이 Isaac Sim에서 실행(sim2sim).

<div class="gallery">
<figure><img src="assets/teraffe-prototype.jpg" alt="Teraffe 리프트 실물"><figcaption>실물 리프트와 블록 체인 구동부</figcaption></figure>
<figure><img src="assets/teraffe-valve-real-d435i.png" alt="실제 밸브 인식 화면"><figcaption>RealSense D435i로 실제 밸브의 면과 중심 추정</figcaption></figure>
</div>

## 주요 성과

| 항목 | 결과 |
|---|---|
| 작업 높이 | 최대 **3.6 m** 높이의 밸브 작업이 가능한 모바일 플랫폼 설계 |
| 밸브 위치 추정 | 실제 밸브를 RealSense D435i로 100회씩 시험해 **정면 100%, 비정면 최소 82%** |
| 시뮬레이션 검증 | Isaac Sim에서 모바일 베이스 + 로봇팔을 구현해 작업 영역과 동작 경로를 미리 검증, 밸브 원 궤적 5바퀴 추종 |
| 강화학습 | MuJoCo 8종 지형 8단계 커리큘럼 끝까지 통과, 학습에 안 쓴 지형에서 **넘어짐 0회, 4바퀴 접촉 96%** |
| sim2sim | MuJoCo 계단 정책을 재학습 없이 Isaac Sim 5.1에서 같은 계단을 오르게 함 |
| 실물 | 리프트 4개의 CAN·RS-485 통신, 엔코더 리밋 기반 안전 제어 완성 |

<div class="gallery">
<figure><img src="assets/mujoco-loco-mixed.jpg" alt="MuJoCo 거친 지형 주행"><figcaption>MuJoCo: 거친 지형에서 다리 길이로 수평을 유지하며 주행</figcaption></figure>
<figure><img src="assets/mujoco-stairs-hero.jpg" alt="MuJoCo 계단 주행"><figcaption>MuJoCo: 계단 오르기 정책</figcaption></figure>
</div>

## 문제 해결

!!! issue "밸브 중심의 깊이가 비어 있음"
    **문제** 검출 박스 중심의 깊이가 inf로 나와 밸브 평면을 만들지 못했다.

    **원인** 밸브 손잡이는 가운데가 비어 있어, 박스 중심 픽셀이 밸브 뒤의 먼 배경을 본다.

    **해결** 중심 주변에 유효한 깊이가 없으면 박스 전체 깊이의 중앙값을 기준으로 깊이 대역을 잡고 RANSAC으로 평면을 맞췄다.

!!! issue "LLM이 말하지 않은 값까지 바꿈"
    **문제** "앞다리만 올려줘"라고 해도 다른 관절과 높이가 임의 값으로 바뀌었다.

    **원인** 출력 JSON은 모든 인자를 채워야 하는데, 모델이 현재 값을 몰라 그럴듯한 값을 지어 넣었다.

    **해결** 매 요청에 현재 상태를 붙이고, "요청하지 않은 항목은 현재 값을 그대로 출력하라"는 규칙을 넣었다.

!!! issue "엔코더를 못 읽으면 리밋 없이 계속 움직임"
    **문제** 실물 리프트에서 엔코더 응답이 끊기면 리밋 검사를 건너뛰고 모터가 계속 돌았다.

    **원인** 각도를 못 읽었을 때를 "리밋에 안 걸렸다"로 처리해, 읽기 실패와 정상 범위를 구분하지 않았다.

    **해결** 각도를 못 읽으면 움직이기 전에도, 감시 루프에서도 모터를 정지시키고 실패를 돌려주게 바꿨다.

!!! issue "바퀴끼리 싸우면서 미끄러져 감"
    **문제** 강화학습 정책이 차체 속도는 맞추는데, 바퀴들이 서로 다른 방향으로 굴러 미끄러짐으로 이동했다.

    **원인** 리워드가 차체 움직임만 보고 바퀴가 실제로 어디로 구르는지는 보지 않았다.

    **해결** 바퀴마다 실제 구름 속도 벡터를 명령 속도와 맞추는 리워드를 넣고, 스워브 IK 피드포워드 + 잔차 액션 구조로 바꿨다.

## 자세한 기록

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/index.html">프로젝트 개요<span>구조, 진행 상태, 알고리즘 목록</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/02-sim-leveling.html">IMU 자동 수평<span>기울기 → 다리별 길이 보정</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/05-sim-valve.html">밸브 인식과 돌리기<span>YOLO + RANSAC 평면, 원 궤적 IK</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/07-real-lift.html">실물 리프트 제어와 안전 장치<span>엔코더 리밋, 통신 오류 시 정지</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/12-mujoco-loco.html">MuJoCo 전방향 주행 강화학습<span>스워브 IK + 잔차, 8단계 커리큘럼</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/13-mujoco-sim2sim.html">sim2sim (MuJoCo → Isaac Sim)<span>재학습 없이 정책 옮기기</span></a></li>
</ul>
