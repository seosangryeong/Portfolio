---
title: FR3 로봇팔 비전 기반 자동 Pick & Place
nav: FR3 로봇팔 Pick & Place
org: 한국원자력연구원 · 인턴연구원
summary: Franka Research 3를 ROS 2로 직접 제어해 손목 RGB-D 카메라로 큐브를 찾아 옮기는 자동 시퀀스를 만들었다. 사람 손 없이 127회 시도 중 116회 이송 성공(91%).
tags: ROS 2, MoveIt 2, Franka Research 3, RealSense D435i, hand-eye 보정, OpenCV
toc: true
---

!!! summary "한 줄 요약"
    연구실에서 개발 중인 로봇팔의 제어와 작업 설계에 참고하려고 **Franka Research 3를 ROS 2로 직접 제어**했다. 제어 스택 구축부터 MoveIt 경로 계획, 테이블 충돌 모델, 카메라 보정(내부·외부·hand-eye)을 거쳐, 손목 RGB-D 카메라로 큐브를 찾아 집고 반대편 트레이에 놓은 뒤 **다시 보고 성공을 확인하는 자동 시퀀스**를 만들었다.

## 개요

| 항목 | 내용 |
|---|---|
| 기간 | 2026.09 – 진행 중 |
| 로봇 | Franka Research 3 + Franka Hand 그리퍼 |
| 카메라 | Intel RealSense D435i (손목 장착). 초기에는 고정형 카메라 |
| 소프트웨어 | ROS 2 Humble, franka_ros2, libfranka, MoveIt 2 |
| 작업 | 40 mm 큐브를 한쪽 트레이에서 반대쪽 트레이로 반복 이송 |

## 맡은 일

- **제어 스택 구축**: franka_ros2 빌드, 실시간 커널 설정, 컨트롤러 켜고 끄기 순서 정리.
- **모션 API**: MoveIt 경로 계획(OMPL), 큐브 쪽으로 내려가고 올라오는 직선 경로, 그리퍼, TCP ↔ link8 변환, 실제와 같은 테이블 충돌 모델.
- **카메라 보정**: 고정 카메라 내부·외부 보정(solvePnP), 손목 카메라 hand-eye 보정(20자세, 방법 5가지 비교, LOO 7.0 mm).
- **인식**: 깊이 평면 맞추기(SVD)와 최소 면적 사각형으로 큐브 윗면의 위치·크기·회전각 검출, 옆면과 다른 물체 걸러내기.
- **자동 시퀀스와 실패 대응**: 위에서 다시 보기, 재검출 실패 시 처음 검출값으로 진행, 놓은 뒤 HOME에서 다시 보고 25 mm 이내면 성공 판정.

**작업 흐름**: 손목 카메라 RGB-D → 큐브 윗면 검출 → 로봇 좌표로 변환 → 큐브 위로 이동 → 위에서 다시 보기 → 직선 하강·잡기 → 반대편 트레이로 이동 → 직선 하강·놓기 → HOME에서 성공 판정 → 반대 방향으로 반복

## 주요 성과

| 항목 | 결과 |
|---|---|
| 자동 이송 | 사람 손 없이 **127회 시도, 잡기 117회(92%), 옮겨 놓기 116회(91%)** |
| hand-eye 보정 | 20자세, 5가지 방법 비교, Leave-one-out 오차 7.0 mm |
| 안전 | 모든 이동은 계획을 먼저 보여 주고 실행 옵션을 따로 줘야 움직임. 직선 경로가 99.9% 미만으로 만들어지면 실행하지 않음 |

## 문제 해결

!!! issue "실물 충돌"
    **문제** Pick & Place 시험 중 손목이 테이블의 알루미늄 레일에 닿아 비상정지했다.

    **원인** 충돌 모델에 레일이 없었고, 로봇 베이스 위치도 실제와 16 cm 어긋나 있었다.

    **해결** 로봇 메시를 직접 재서 실제와 같은 테이블 충돌 모델을 넣고, 목표점에 높이 3 cm 여유를 따로 검사하게 했다.

!!! issue "큐브의 로봇 쪽 가장자리를 잡음"
    **문제** 늘 큐브 중심보다 로봇 쪽을 잡았고, 몇 번은 미끄러져 놓쳤다.

    **원인** 비스듬히 본 깊이에서 카메라에서 먼 쪽 가장자리가 빠져, 윗면이 30–35 mm로 잘리고 중심이 로봇 쪽으로 밀렸다.

    **해결** 큐브 바로 위에서 멈추고 한 번 더 본 뒤 내려가게 바꿨다.

!!! issue "높이(Z)가 틀림"
    **문제** 보정으로 계산한 큐브 높이가 실제와 어긋났다.

    **원인** hand-eye 보정은 회전·수평 위치보다 높이 방향 오차가 크게 남았다.

    **해결** 높이는 직접 잰 트레이 바닥과 큐브 크기로 정하고, 보정값은 수평 위치와 회전에만 썼다.

## 자세한 기록

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/fr3/index.html">프로젝트 개요<span>좌표 변환 체인, 안전 장치</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/fr3/02-motion.html">모션 API와 Pick & Place<span>충돌 모델, 직선 하강</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/fr3/04-hand-eye.html">손목 카메라와 hand-eye 보정<span>깊이로 큐브 윗면 검출</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/fr3/05-auto-transfer.html">자동 이송 시퀀스<span>127회 시도 중 116회 성공</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/fr3/07-calibration.html">카메라 보정 정리<span>내부·외부·hand-eye</span></a></li>
</ul>
