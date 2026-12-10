---
title: 대학원 수업 프로젝트 (LLM 로봇 제어 · 딥러닝 · 비전)
nav: 대학원 수업 프로젝트
org: UST 인공지능학과 석사과정
thumb: final-robot.jpg
summary: LLM Function Calling으로 Webots 모바일 로봇과 Isaac Sim 모바일 매니퓰레이터를 자연어로 제어했다. 딥러닝 분류기 실험, GPT-4o 비전 물품 찾기 챗봇, 비전 수학 기법을 공부했다.
tags: LLM, Function Calling, Isaac Sim, MoveIt 2, Webots, PyTorch, GPT-4o
toc: true
---

!!! summary "한 줄 요약"
    UST 인공지능학과 석사과정에서 들은 수업의 과제 프로젝트다. 핵심은 **거대언어모델(LLM)로 로봇을 제어하는 과제 두 가지**로, LLM이 자연어 명령을 정해 둔 함수 호출로 바꾸고 실제 움직임은 로봇 쪽 코드가 맡는 구조로 만들었다.

![레일 위의 Panda 로봇팔](assets/final-robot.jpg)
*기말과제: Isaac Sim 우주선 안에서 레일 위를 오가는 Franka Panda.*

## 거대언어모델기반 로봇제어 이론 및 실습 (2025.09 – 2025.12)

### 중간과제: LLM으로 캔 찾아 집기 (Webots)

- "탐색하다가 캔을 발견하면 잡아줘" 같은 명령을 OpenAI Function Calling으로 `move_robot`, `pick_can`, `drop_can` 함수 호출로 바꿈. 여러 단계 명령은 함수 호출 여러 개로 나눠 차례로 실행.
- 캔이 안 보이면 거리 센서로 장애물을 피하며 탐색하고, 보이면 거리 센서를 무시하고 곧장 접근(캔도 장애물로 잡히기 때문).
- **결과**: 집기·탐색 후 집기·이동 후 내려놓기 등 5가지 시험을 각 25회 해서 **모두 성공(100%)**.

![Webots 시뮬레이션](assets/mid-webots.jpg)
*왼쪽이 Webots 맵, 오른쪽이 자연어 명령을 넣는 웹 화면.*

### 기말과제: 우주선 안 모바일 매니퓰레이터 LLM 제어 (Isaac Sim)

- 무중력 우주선 내부를 Isaac Sim으로 만들고, 레일(직선 관절)과 기둥(회전 관절) 위의 Franka Panda가 "버튼 눌러줘", "레버 내려줘" 명령으로 움직이게 함.
- LLM이 레일 이동·회전·팔 목표 위치 함수를 고르면, ROS 2 제어 노드가 레일·회전 관절은 바로, 팔은 **MoveIt 2**로 궤적과 역기구학을 풀어 Isaac Sim에 보냄.
- **결과**: 위치가 고정된 버튼과 레버 조작은 매번 성공.

## 딥러닝 / 고급 딥러닝 (2024)

- RNN, VAE부터 그래프 신경망, 에너지 기반 모델, 정규화 흐름, 확산 모델까지 공부하고 PyTorch로 실습.
- 과제로 **포켓몬 150종 이미지 분류기**를 만들고, 초기화·정규화·옵티마이저·학습률 스케줄러를 하나씩 바꿔 정확도를 비교(기준 55.4% → 배치 정규화 56.0%, SGD는 3.0%로 학습 실패 등). Grad-CAM으로 모델이 본 영역 확인.

## 패턴인식 및 기계학습 (2024)

- 과제로 **사진으로 실험실 물품 위치를 찾는 챗봇**을 만듦. GPT-4o 비전으로 사진 속 모델명을 읽는 **인식** 단계와, 표기가 제각각인 물품관리대장에서 그 이름을 찾는 **검색** 단계로 나눔.
- 이론으로 확률 분포, 정보 이론, 베이즈 학습을 공부.

## 컴퓨터비전을 위한 수학적 기법 (2024)

- 벡터 기하, 선형시스템, 고유값 분해, PCA, SVD, 강건 추정, 최적화를 공부. 연구에서 쓴 평면 맞추기(RANSAC + SVD)와 카메라 보정의 수학적 바탕이 됐다.

## 자세한 기록

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/academic_note/grad/index.html">거대언어모델기반 로봇제어<span>LLM, Function Calling, 중간·기말과제</span></a></li>
<li><a href="https://seosangryeong.github.io/academic_note/grad/02-deep-learning.html">딥러닝 / 고급 딥러닝<span>포켓몬 분류기 실험</span></a></li>
<li><a href="https://seosangryeong.github.io/academic_note/grad/03-prml.html">패턴인식 및 기계학습<span>물품 위치 찾기 챗봇</span></a></li>
<li><a href="https://seosangryeong.github.io/academic_note/grad/01-cv.html">컴퓨터비전을 위한 수학적 기법<span>SVD, PCA, 강건 추정</span></a></li>
</ul>
