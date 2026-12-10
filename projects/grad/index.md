---
title: 대학원 수업 프로젝트 (LLM 로봇 제어 · 딥러닝 · 비전)
nav: 대학원 수업 프로젝트
org: UST 인공지능학과 석사과정
thumb: final-robot.jpg
summary: LLM의 Function Calling으로 Webots 모바일 로봇과 Isaac Sim 모바일 매니퓰레이터를 자연어로 제어했습니다. 딥러닝 분류기 실험, GPT-4o 비전 기반 물품 찾기 챗봇, 컴퓨터비전 수학 기법도 공부했습니다.
tags: LLM, Function Calling, Isaac Sim, MoveIt 2, Webots, PyTorch, GPT-4o
toc: true
---

!!! summary "소개"
    UST 인공지능학과 석사과정에서 수행한 수업 프로젝트입니다. 대표 과제는 **거대언어모델(LLM)로 로봇을 제어하는 두 가지 과제**로, LLM은 자연어 명령을 미리 정의한 함수 호출로 바꾸고 실제 동작은 로봇 제어 코드가 담당하도록 설계하여 동작의 예측 가능성과 안전성을 확보했습니다.

![레일 위의 Panda 로봇팔](assets/final-robot.jpg)
*기말과제: Isaac Sim 우주선 내부에서 레일을 따라 이동하는 Franka Panda*

## 거대언어모델기반 로봇제어 이론 및 실습 (2025.09 – 2025.12)

### 중간과제: LLM으로 캔 찾아 집기 (Webots)

- "탐색하다가 캔을 발견하면 잡아줘"와 같은 명령을 OpenAI Function Calling으로 `move_robot`, `pick_can`, `drop_can` 함수 호출로 변환했습니다. 여러 단계로 된 명령은 함수 호출 여러 개로 나누어 순서대로 실행하도록 했습니다.
- 캔이 보이지 않으면 거리 센서로 장애물을 피하며 탐색하고, 캔이 보이면 거리 센서를 무시하고 바로 접근하도록 설계했습니다. 캔 자체도 거리 센서에 장애물로 감지되기 때문입니다.
- **결과:** 파지, 탐색 후 파지, 이동 후 내려놓기 등 5가지 시험을 각 25회씩 수행하여 **모두 성공(100%)** 했습니다.

![Webots 시뮬레이션](assets/mid-webots.jpg)
*왼쪽은 Webots 환경, 오른쪽은 자연어 명령을 입력하는 웹 화면*

### 기말과제: 우주선 내부 모바일 매니퓰레이터 LLM 제어 (Isaac Sim)

- 무중력 우주선 내부를 Isaac Sim으로 구성하고, 레일(직선 관절)과 기둥(회전 관절) 위의 Franka Panda가 "버튼 눌러줘", "레버 내려줘"와 같은 명령으로 동작하도록 했습니다.
- LLM이 레일 이동, 회전, 로봇팔 목표 위치 함수를 선택하면, ROS 2 제어 노드가 레일과 회전 관절은 바로 제어하고 로봇팔은 **MoveIt 2**로 궤적과 역기구학을 계산해 Isaac Sim에 전달하도록 구성했습니다.
- **결과:** 위치가 고정된 버튼과 레버 조작을 매 시도마다 성공적으로 수행했습니다.

## 딥러닝 / 고급 딥러닝 (2024)

- RNN, VAE부터 그래프 신경망, 에너지 기반 모델, 정규화 흐름, 확산 모델까지 학습하고 PyTorch로 실습했습니다.
- 과제로 **포켓몬 150종 이미지 분류기**를 만들고, 초기화, 정규화, 옵티마이저, 학습률 스케줄러를 하나씩 바꿔 가며 성능을 비교했습니다(기준 모델 55.4%, 배치 정규화 적용 시 56.0% 등). Grad-CAM으로 모델이 주목한 영역도 확인했습니다.

## 패턴인식 및 기계학습 (2024)

- 과제로 **사진으로 실험실 물품의 보관 위치를 찾아 주는 챗봇**을 개발했습니다. GPT-4o 비전으로 사진 속 모델명을 읽는 **인식** 단계와, 표기가 제각각인 물품관리대장에서 해당 물품을 찾는 **검색** 단계로 나누어 설계했습니다.
- 이론으로는 확률 분포, 정보 이론, 베이즈 학습을 공부했습니다.

## 컴퓨터비전을 위한 수학적 기법 (2024)

- 벡터 기하, 선형시스템, 고유값 분해, PCA, SVD, 강건 추정, 최적화를 공부했습니다. 이 내용은 이후 연구에서 사용한 평면 추정(RANSAC, SVD)과 카메라 보정의 바탕이 되었습니다.

## 자세한 기록

수업 내용과 과제 과정은 학업 노트에 정리해 두었습니다.

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/academic_note/grad/index.html">거대언어모델기반 로봇제어<span>LLM, Function Calling, 중간·기말과제</span></a></li>
<li><a href="https://seosangryeong.github.io/academic_note/grad/02-deep-learning.html">딥러닝 / 고급 딥러닝<span>포켓몬 분류기 실험</span></a></li>
<li><a href="https://seosangryeong.github.io/academic_note/grad/03-prml.html">패턴인식 및 기계학습<span>물품 위치 찾기 챗봇</span></a></li>
<li><a href="https://seosangryeong.github.io/academic_note/grad/01-cv.html">컴퓨터비전을 위한 수학적 기법<span>SVD, PCA, 강건 추정</span></a></li>
</ul>
