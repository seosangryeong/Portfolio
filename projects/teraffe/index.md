---
title: Teraffe 고소 밸브 조작 모바일 로봇
nav: Teraffe 고소작업로봇
org: 한국원자력연구원 로봇응용연구실 · 인턴연구원
thumb: teraffe-integrated-sim.jpg
summary: 원자력 시설의 높은 곳(최대 3.6 m)에 있는 밸브를 조작하는 4륜 고소작업로봇입니다. ROS 2 제어 시스템, 리프트 하드웨어 제어, 비전 기반 밸브 인식, 강화학습 주행을 맡았습니다.
tags: ROS 2, Isaac Sim, MuJoCo, 강화학습, CAN, RS-485, YOLO, SolidWorks
toc: true
---

!!! summary "프로젝트 소개"
    원자력 시설의 높은 곳에 설치된 밸브를 사람 대신 조작하는 **4륜 이동형 고소작업로봇**입니다. 3단 텔레스코픽 리프트로 된 다리 4개의 길이를 각각 조절해 높이(1.7–3.55 m)와 차체 수평을 맞추고, 상부에 로봇팔을 얹어 작업합니다. 저는 **로봇 제어 시스템 전반**과 **텔레스코픽 리프트 구조 설계**를 맡고 있습니다.

![Teraffe 통합 운용 시뮬레이션](assets/teraffe-integrated-sim.jpg)
*원자력 시설을 모사한 Isaac Sim 환경에서 Franka Panda를 탑재하고 고소 작업을 수행하는 Teraffe*

## 개요

| 항목 | 내용 |
|---|---|
| 기간 | 2026.04 – 진행 중 |
| 구성 | 3인 팀 (본인: 제어 시스템 개발, 텔레스코픽 리프트 구조 설계 / 팀원: 서스펜션, 보조 실린더 설계) |
| 로봇 사양 | 질량 약 80–120 kg, 높이 1700–3550 mm, 독립 조향·구동 바퀴 모듈 4개, 3단 텔레스코픽 리프트 4개 |
| 발표 | 2026 한국원자력학회 춘계학술발표회 포스터, KAERI 원자력로봇부 발표 (2026.10) |

### 개발 배경

기존의 3륜 옴니휠 고소작업 로봇(TeLoS)은 원자력 시설의 단차와 그레이팅 바닥에서 주행이 불안정했고, 상부 작업 중 흔들림이 생겼으며, 밸브를 돌릴 때의 반력을 충분히 버티지 못했습니다. 이를 해결하기 위해 바퀴마다 조향과 구동을 따로 하는 4륜 구조로 바꾸고, 다리 4개를 각각 늘여 상부 플랫폼의 수평을 유지하는 구조로 새로 설계했습니다.

![하드웨어 설계](assets/teraffe-hw-design.png)
*왼쪽부터 전체 구조, 리프트 상단의 블록 체인 하우징, 체인 블록*

## 맡은 역할

- **ROS 2 기반 제어 시스템 (Isaac Sim):** 조이스틱 하나로 애커만 조향, 게걸음, 제자리 회전, 직진의 네 가지 주행과 다리 높이·기울기를 제어하도록 구현했습니다. 차체 기울기를 읽어 다리 길이로 보정하는 **자동 수평 제어**와 1 m 단차를 넘는 동작도 개발했습니다.
- **로봇팔 제어와 비전:** Franka Panda의 역기구학을 MoveIt 2, roboticstoolbox, ikpy 세 가지 방식으로 구현해 비교했습니다. **YOLO와 깊이 정보, RANSAC 평면 추정**으로 밸브 면과 중심을 찾고, 손잡이 살이 없는 지점에서 원 궤적을 따라 밸브를 돌리는 동작을 만들었습니다.
- **자연어 명령:** 로컬 LLM(Ollama gemma3:4b)의 Function Calling을 이용해 "앞다리만 올려줘"와 같은 명령을 관절 값으로 변환하도록 했습니다.
- **실물 리프트 하드웨어:** 주 모터 AK80-64(CAN), 보조 모터 Dynamixel(RS-485), 절대 엔코더 AMT212(RS-485)의 통신과 상태 모니터링 UI를 개발했습니다. 엔코더 각도 범위 안에서만 움직이도록 하는 ROS 2 리프트 제어와 안전 정지 기능도 구현했습니다.
- **강화학습 주행:** Isaac Lab과 MuJoCo Warp(GPU 4096개 환경 병렬)에서 다리 길이, 조향, 바퀴를 함께 사용하는 전방향 주행 정책을 학습했습니다. MuJoCo에서 학습한 계단 정책은 재학습 없이 Isaac Sim에서도 동작하도록 옮겼습니다(sim2sim).

<div class="gallery">
<figure><img src="assets/teraffe-prototype.jpg" alt="Teraffe 리프트 실물"><figcaption>실물 리프트와 블록 체인 구동부</figcaption></figure>
<figure><img src="assets/teraffe-valve-real-d435i.png" alt="실제 밸브 인식 화면"><figcaption>RealSense D435i로 실제 밸브의 면과 중심을 추정하는 화면</figcaption></figure>
</div>

## 주요 성과

| 항목 | 결과 |
|---|---|
| 작업 높이 | 최대 **3.6 m** 높이의 밸브를 다룰 수 있는 모바일 플랫폼 설계 |
| 밸브 위치 추정 | 실제 밸브로 각 100회 시험하여 **정면 100%, 비정면 최소 82%** 성공 |
| 시뮬레이션 검증 | 모바일 베이스와 로봇팔을 통합해 작업 영역과 동작 경로를 사전 검증, 밸브 원 궤적 5바퀴 추종 |
| 강화학습 | 8종 지형의 8단계 커리큘럼을 모두 통과, 학습하지 않은 지형에서 **전도 0회, 4바퀴 접지율 96%** |
| sim2sim | MuJoCo에서 학습한 계단 정책을 재학습 없이 Isaac Sim 5.1에서 실행 |
| 실물 하드웨어 | 리프트 4개의 CAN·RS-485 통신과 엔코더 기반 안전 제어 구현 |

<div class="gallery">
<figure><img src="assets/mujoco-loco-mixed.jpg" alt="MuJoCo 거친 지형 주행"><figcaption>거친 지형에서 다리 길이로 수평을 유지하며 주행하는 정책</figcaption></figure>
<figure><img src="assets/mujoco-stairs-hero.jpg" alt="MuJoCo 계단 주행"><figcaption>계단을 오르는 정책</figcaption></figure>
</div>

## 문제 해결 과정

!!! issue "밸브 중심의 깊이 값이 비어 있는 문제"
    **문제** 검출 영역 중심의 깊이 값이 무한대로 나와 밸브 평면을 추정할 수 없었습니다.

    **원인** 밸브 손잡이는 가운데가 비어 있어, 중심 픽셀이 밸브 뒤의 먼 배경을 가리키고 있었습니다.

    **해결** 중심 주변에 유효한 깊이가 없으면 검출 영역 전체의 중앙값을 기준 깊이로 사용하고, 그 대역 안의 점으로 RANSAC 평면을 추정하도록 개선했습니다.

!!! issue "LLM이 요청하지 않은 값까지 바꾸는 문제"
    **문제** "앞다리만 올려줘"라고 명령해도 다른 관절과 높이가 임의의 값으로 바뀌었습니다.

    **원인** 출력 형식상 모든 값을 채워야 하는데, 모델이 현재 상태를 알지 못해 임의의 값을 넣고 있었습니다.

    **해결** 요청마다 현재 상태를 함께 전달하고, 요청하지 않은 항목은 현재 값을 그대로 유지하도록 프롬프트 규칙을 추가했습니다.

!!! issue "엔코더 통신이 끊기면 리밋 검사가 무시되는 문제"
    **문제** 실물 리프트에서 엔코더 응답이 끊기면 각도 제한 검사를 건너뛰고 모터가 계속 회전했습니다.

    **원인** 각도를 읽지 못한 경우를 '제한에 걸리지 않음'으로 처리해, 읽기 실패와 정상 상태를 구분하지 못했습니다.

    **해결** 각도를 읽지 못하면 동작 전과 감시 루프 모두에서 즉시 모터를 정지하도록 바꿔, 통신 오류 상황에서도 안전하게 멈추도록 했습니다.

!!! issue "바퀴끼리 서로 미끄러지며 이동하는 문제"
    **문제** 강화학습 정책이 차체 속도는 맞췄지만, 바퀴들이 서로 다른 방향으로 굴러 미끄러지면서 이동했습니다.

    **원인** 보상 함수가 차체의 움직임만 평가하고, 각 바퀴가 실제로 어느 방향으로 구르는지는 반영하지 않았습니다.

    **해결** 바퀴별 실제 구름 속도를 명령 속도와 맞추는 보상을 추가하고, 기구학 기반 조향 계산에 정책이 보정값을 더하는 구조로 바꿨습니다.

## 자세한 기록

개발 과정 전체는 연구 노트에 정리해 두었습니다.

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/index.html">프로젝트 개요<span>구조, 진행 상태, 사용 알고리즘</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/02-sim-leveling.html">IMU 자동 수평 제어<span>기울기에 따른 다리별 길이 보정</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/05-sim-valve.html">밸브 인식과 조작<span>YOLO, RANSAC 평면, 원 궤적 IK</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/07-real-lift.html">실물 리프트 제어와 안전 장치<span>엔코더 리밋, 통신 오류 시 정지</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/12-mujoco-loco.html">MuJoCo 전방향 주행 강화학습<span>8단계 지형 커리큘럼</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/teraffe/13-mujoco-sim2sim.html">sim2sim (MuJoCo → Isaac Sim)<span>재학습 없이 정책 이식</span></a></li>
</ul>
