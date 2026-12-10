---
title: PipeRobot 배관 외부 주행 로봇
nav: PipeRobot 배관 로봇
org: 한국원자력연구원 · 개인 프로젝트 · 특허 출원
thumb: pipe-robot.jpg
summary: 보온재로 덮인 배관의 바깥 면을 따라 수평 곡관까지 통과하는 경량 로봇입니다. 기구 설계와 제작부터 IMU 자세 제어, 무선 통신, 실험 검증까지 직접 수행했고 특허를 출원했습니다.
tags: SolidWorks, 3D 프린팅, Arduino, IMU, PD 제어, RS-485, TCP/IP, C++
toc: true
---

!!! summary "프로젝트 소개"
    플랜트 배관의 **바깥 면을 따라 주행하며** 검사 장비를 운반하는 경량 로봇입니다. 아치형 날개로 배관을 감싸 고정하고, 앞뒤 두 구동 모듈의 바퀴로 이동합니다. 모듈마다 기울기 센서를 달아 **Roll은 PD 제어로 바로 세우고, 앞뒤 Yaw 차이에 따라 좌우 바퀴 속도를 조절**하여, 기존 로봇이 통과하지 못하던 수평 배관의 90° 곡관을 주행했습니다.

![배관 위의 PipeRobot](assets/pipe-robot.jpg)
*왼쪽: 두 구동 모듈을 연결한 3D 모델 / 오른쪽: 배관 목업 위의 실물*

## 개요

| 항목 | 내용 |
|---|---|
| 기간 | 2024.12 – 2025.12 |
| 구성 | 개인 프로젝트. 개념 설계는 지도 박사님과 방향을 함께 잡았고, 상세 설계·제작·제어·통신·실험은 직접 수행 |
| 특허 | 「배관 외주 주행 로봇」 출원 (출원번호 10-2026-0035752) |
| 하드웨어 | Arduino UNO R4 WiFi, JS-R8 모터 8개(주행 4, 날개 4), 9축 IMU 2개, 3D 프린팅 구조 |

### 개발 배경

발전소와 플랜트의 배관은 대부분 보온재로 덮여 있고 높거나 좁은 곳에 있어, 검사할 때마다 비계를 설치하고 철거해야 합니다. 이 비용이 검사비의 80% 이상을 차지합니다. 보온재 위에서 배관 손상을 측정하는 펄스 와전류(PEC) 장비를 싣는 기존 로봇(약 36 kg)은 **수평 배관의 곡관을 통과하지 못했기 때문에**, 곡관 주행이 가능한 가벼운 로봇을 새로 개발했습니다.

## 맡은 역할

- **기구 설계와 제작:** KS 규격 배관 목업(외경 318.4 mm, 엘보 곡률 반경 457 mm), 날개 그리핑 구동 모듈, 스프링 지지 바퀴, 2자유도 모듈 연결부를 설계했습니다. 무게를 줄이기 위해 **날개만 능동으로 움직이고 나머지 관절은 수동**으로 두었습니다.
- **제어와 통신:** Arduino UNO R4 WiFi를 무선 서버로 두고, 휴대용 PC의 GUI로 원격 조종하도록 구성했습니다. 모터 8개와 IMU 2개는 RS-485 데이지 체인으로 연결했습니다.
- **자세 제어:** IMU 기반 Roll PD 안정화와, 앞뒤 모듈의 Yaw 차이에 비례한 좌우 바퀴 속도 보정을 구현했습니다.
- **확장 설계:** 배관 둘레를 따라 회전하는 곡선 랙 앤 피니언 모듈과 T자 분기관 주행 방법을 설계했습니다.

<div class="gallery">
<figure><img src="assets/pipe-experiment.jpg" alt="곡관 주행 실험"><figcaption>직선 구간에서 곡관을 지나 통과하는 실험</figcaption></figure>
<figure><img src="assets/pipe-rotate-robot.png" alt="회전 모듈 설계"><figcaption>배관 둘레 회전 모듈 설계</figcaption></figure>
</div>

## 주요 성과

| 항목 | 결과 |
|---|---|
| 곡관 주행 | 기존 로봇이 불가능했던 수평 배관 **90° 곡관 연속 주행** |
| 자세 유지 | 곡관 이동 중 IMU 기반 자세 제어로 베이스 수평 유지 |
| 경량화 | 기존 로봇(모터 22개, 약 36 kg) 대비 모터 8개의 3D 프린팅 경량 구조 |
| 무선 조종 | ZigBee(250 kbps)에서 Wi-Fi TCP/IP 기반 원격 조종으로 개선 |
| 특허 | 로봇 메커니즘으로 특허 출원 |
| 남은 과제 | 수직 배관 등반은 캐스터와 추력 모터 추가 등을 시도했으나 아직 성공하지 못해 향후 과제로 남겨 두었습니다 |

![곡관 통과 과정](assets/pipe-curve-sequence.png)
*두 구동 모듈이 수평 배관의 곡관을 통과하는 과정*

## 문제 해결 과정

!!! issue "곡관에서 모듈 사이가 당겨지고 미끄러지는 문제"
    **문제** 좌우 바퀴를 같은 속도로 돌리면 곡관에서 앞뒤 모듈 사이 거리가 변하고, 연결부에 장력이 걸려 바퀴가 미끄러졌습니다.

    **원인** 곡관의 바깥쪽 바퀴는 안쪽보다 더 긴 거리를 이동해야 하는데, 좌우를 같은 속도로 구동하고 있었습니다.

    **해결** 앞뒤 모듈의 Yaw 차이에 비례해 바깥쪽 바퀴는 빠르게, 안쪽 바퀴는 느리게 하는 보정 항을 추가해 모듈 간 거리를 일정하게 유지했습니다.

!!! issue "전원을 켤 때마다 날개 자세가 달라지는 문제"
    **문제** 전원을 켤 때마다 날개 위치가 달라, 첫 동작에서 날개가 비대칭으로 움직이거나 부품끼리 부딪힐 위험이 있었습니다.

    **원인** 이전에 전원이 꺼진 위치에서 그대로 동작을 시작하고 있었습니다.

    **해결** 부팅 시 날개를 기준 각도로 맞추는 초기화 과정을 넣고, 초기화가 끝나기 전에는 명령을 받지 않도록 했습니다.

## 자세한 기록

개발 과정 전체는 연구 노트에 정리해 두었습니다.

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/index.html">프로젝트 개요<span>기존 로봇 비교, 구조, 진행 상태</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/02-drive-module.html">구동 모듈 설계<span>날개 그리핑, 스프링 지지 바퀴</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/03-controller.html">제어기와 무선 통신<span>RS-485 체인, TCP/IP GUI</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/04-tilt-control.html">기울기 센서 자세 제어<span>Roll PD, Yaw 차이 보정</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/05-curve-test.html">곡관 주행 실험<span>바퀴 3종 비교</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/06-rotate-module.html">회전 모듈과 T자 배관<span>곡선 랙 앤 피니언</span></a></li>
</ul>
