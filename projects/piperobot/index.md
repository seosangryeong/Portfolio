---
title: PipeRobot 배관 외부 주행 로봇
nav: PipeRobot 배관 로봇
org: 한국원자력연구원 · 개인 프로젝트 · 특허 출원
thumb: pipe-robot.jpg
summary: 보온재 배관 바깥 면을 타고 수평 곡관까지 통과하는 경량 로봇. 기구 설계·제작부터 IMU 자세 제어, 무선 통신, 실험까지 혼자 맡았고 특허를 출원했다.
tags: SolidWorks, 3D 프린팅, Arduino, IMU, PD 제어, RS-485, TCP/IP, C++
toc: true
---

!!! summary "한 줄 요약"
    플랜트 배관의 **바깥 면을 따라 달리며** 검사장비를 실어 나르는 경량 로봇이다. 아치형 날개로 배관을 감싸 조이고, 앞뒤 두 구동 모듈의 바퀴로 주행한다. 모듈마다 기울기 센서를 달아 **Roll은 PD 제어로 바로 세우고, 앞뒤 Yaw 차이로 좌우 바퀴 속도를 나눠** 기존 로봇이 못 돌던 수평 배관의 90° 곡관을 통과했다.

![배관 위의 PipeRobot](assets/pipe-robot.jpg)
*왼쪽: 앞뒤 구동 모듈 두 개를 이은 3D 모델. 오른쪽: 배관 목업 위의 실물.*

## 개요

| 항목 | 내용 |
|---|---|
| 기간 | 2024.12 – 2025.12 |
| 구성 | 개인 프로젝트. 개념 설계는 지도 박사님과 함께 방향을 잡고, 상세 기구 설계·제작·제어·통신·실험은 혼자 진행 |
| 특허 | 「배관 외주 주행 로봇」 출원 (출원번호 10-2026-0035752) |
| 하드웨어 | Arduino UNO R4 WiFi, JS-R8 모터 8개(주행 4, 날개 4), 9축 IMU 2개, 3D 프린팅 구조 |

**왜 만들었나.** 발전소·플랜트 배관은 대부분 보온재로 덮여 있고 높거나 좁은 곳에 있어, 검사하려면 비계를 세웠다 철거해야 한다(검사비의 80% 이상). 보온재 위에서 배관 손상을 재는 펄스 와전류(PEC) 장비를 싣고 다니는 기존 로봇(약 36 kg)은 **수평 배관의 곡관을 돌지 못했다.** 그래서 곡관을 도는 가벼운 로봇을 새로 만들었다.

## 맡은 일

- **기구 설계·제작**: KS 규격 배관 목업(외경 318.4 mm, 엘보 곡률 반경 457 mm), 날개 그리핑 구동 모듈, 스프링 지지 바퀴, 2자유도 모듈 연결부. 무게를 줄이려고 **날개만 능동, 나머지 관절은 수동**으로 설계.
- **제어·통신**: Arduino UNO R4 WiFi가 핫스팟·TCP 서버가 되고, 휴대용 PC GUI가 원격 조종. 모터 8개와 IMU 2개를 RS-485 데이지 체인으로 연결.
- **자세 제어**: IMU 기반 Roll PD 안정화(목표 Roll 0), 앞뒤 Yaw 차이 비례 보정과 좌우 차동 속도 믹싱.
- **확장 설계**: 배관 둘레를 도는 곡선 랙 앤 피니언 회전 모듈, T자 분기관 주행 방법.

<div class="gallery">
<figure><img src="assets/pipe-experiment.jpg" alt="곡관 주행 실험"><figcaption>직선 → 곡관 진입 → 통과 실험</figcaption></figure>
<figure><img src="assets/pipe-rotate-robot.png" alt="회전 모듈 설계"><figcaption>배관 둘레 회전 모듈 설계</figcaption></figure>
</div>

## 주요 성과

| 항목 | 결과 |
|---|---|
| 곡관 주행 | 수평 배관의 **90° 곡관 연속 주행** (기존 로봇은 불가) |
| 자세 유지 | 곡관 이동 중 IMU 기반 자세 제어로 베이스 수평 유지 |
| 경량화 | 기존 로봇 모터 22개·약 36 kg → 모터 8개, 3D 프린팅 경량 구조 |
| 무선 | ZigBee(250 kbps) → Wi-Fi TCP/IP 원격 조종 |
| 특허 | 로봇 메커니즘으로 특허 출원 |
| 한계 | 수직 배관 등반은 캐스터·추력 모터 추가 등을 시도했으나 성공하지 못함 |

![곡관 통과 시퀀스](assets/pipe-curve-sequence.png)
*두 구동 모듈이 수평 배관의 곡관을 지나는 과정.*

## 문제 해결

!!! issue "곡관에서 모듈 사이가 당겨지고 미끄러짐"
    **문제** 좌우 바퀴를 같은 속도로 굴리면 곡관에서 앞뒤 모듈 사이 거리가 바뀌고, 연결부에 장력이 걸려 바퀴가 미끄러졌다.

    **원인** 곡관 바깥쪽 바퀴는 안쪽보다 먼 길을 가야 하는데 좌우를 같은 속도로 굴렸다.

    **해결** 앞뒤 Yaw 차이에 비례해 바깥쪽 바퀴를 빠르게, 안쪽을 느리게 하는 보정 항을 더해 모듈 간 거리를 유지했다.

!!! issue "켤 때마다 날개 자세가 다름"
    **문제** 전원을 켤 때 날개 위치가 매번 달라, 첫 동작에서 날개가 비대칭으로 움직이거나 기구끼리 부딪힐 수 있었다.

    **원인** 이전에 꺼진 위치에서 그대로 시작했다.

    **해결** 부팅 시 날개를 기준 각도로 맞추는 초기화를 넣고, 끝나기 전에는 명령을 받지 않게 했다.

## 자세한 기록

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/index.html">프로젝트 개요<span>기존 로봇 비교, 구조, 진행 상태</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/02-drive-module.html">구동 모듈 설계<span>날개 그리핑, 스프링 지지 바퀴</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/03-controller.html">제어기와 무선 통신<span>RS-485 체인, TCP/IP GUI</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/04-tilt-control.html">기울기 센서 자세 제어<span>Roll PD, Yaw 차이 보정</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/05-curve-test.html">곡관 주행 실험<span>바퀴 3종 비교</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/piperobot/06-rotate-module.html">회전 모듈과 T자 배관<span>곡선 랙 앤 피니언</span></a></li>
</ul>
