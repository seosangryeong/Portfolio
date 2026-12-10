---
title: 출입문 개방 장치 · 드론 방사선 측정
nav: 출입문 개방 장치 · 드론 측정
org: 한국원자력연구원 로봇응용연구실
thumb: radiation-map.png
summary: 원전 내부 출입문을 열고 고정하는 로봇 장치의 구동부를 ESP32와 다이나믹셀로 개발했고(학회 포스터 공저), 드론에 장착한 방사선 계수기 값을 LTE로 전송해 지도와 Isaac Sim에 표시했습니다.
tags: ESP32, Arduino, Dynamixel, RS-485, LTE, GPS, PyQt5, Isaac Sim
toc: true
---

!!! summary "프로젝트 소개"
    연구실에서 맡았던 장치 개발 두 가지입니다. 하나는 **원전 내부 출입문을 열고 고정하는 로봇 장치**의 직선 다단 구동부와 문 열기·후크 모듈 제어이고, 다른 하나는 **드론에 장착한 방사선 계수기 값과 GPS 위치를 LTE로 전송하여** 지도와 Isaac Sim에 시각화하는 측정 시스템입니다.

## 출입문 개방 장치

| 항목 | 내용 |
|---|---|
| 기간 | 2024.03 – 2024.12 |
| 발표 | 2024 한국원자력학회 춘계학술발표회 포스터 "Development of a Door Opening Device for Mobile Robots" (공저) |
| 구성 | ESP32, 다이나믹셀 X 시리즈, MAX485(RS-485 변환), MightyZap 선형 액추에이터 |

- **직선 다단 장치:** 다이나믹셀 하나로 여러 단이 직선으로 늘어나고 줄어드는 장치를 스위치로 제어했습니다. 처음에는 전류로 끝단을 감지해 원점을 잡은 뒤 **위치 제어**로 움직였고, 이후 원점 설정이 필요 없는 **속도 제어와 전류 감시** 방식으로 개선해 끝단이나 걸림이 감지되면 토크를 끄도록 했습니다.
- **문 열기·후크 모듈:** ESP32를 Wi-Fi TCP 서버로 구성하여, 간단한 문자열 명령으로 팔 뻗기, 손잡이 돌리기, 붙잡기, 문고리 걸기를 수행하도록 했습니다. 다이나믹셀과 MightyZap이 하나의 RS-485 버스를 함께 사용하도록 구성했습니다.

## 드론 방사선 측정 · 위치 전송

| 단계 | 구현 내용 |
|---|---|
| 측정 | GM 계수기 펄스를 Arduino 인터럽트로 세고, 60초 이동 창으로 매초 분당 계수(CPM)를 갱신 |
| 위치·전송 | SIM7000E 모듈로 GPS 위경도를 받아 LTE TCP로 서버에 전송 |
| 지도 표시 | PyQt5 수신 프로그램에서 OpenStreetMap 위에 CPM을 색(파랑 → 빨강)으로 표시 |
| 3D 시각화 | 연구실 건물을 SolidWorks로 모델링해 Isaac Sim에 불러오고, 위경도를 지역 좌표로 변환하여 측정점을 3D로 표시 |
| 케이스 | 3D 프린팅 2층 구조 (1층 GM 계수기, 2층 LTE 모듈과 배터리) |

<div class="gallery">
<figure><img src="assets/radiation-map.png" alt="지도에 표시한 측정 위치"><figcaption>LTE로 수신한 측정 위치를 지도에 표시 (점 색은 CPM)</figcaption></figure>
<figure><img src="assets/isaac-cpm.png" alt="Isaac Sim 측정점 시각화"><figcaption>Isaac Sim에서 건물 위에 표시한 측정점 (시험용 데이터)</figcaption></figure>
<figure><img src="assets/drone-case.png" alt="드론 측정 장치 케이스"><figcaption>3D 프린팅으로 제작한 측정 장치 케이스</figcaption></figure>
</div>

## 문제 해결 과정

!!! issue "GPS 위경도의 소수점 자리가 잘리는 문제"
    **문제** 드론이 수십 m를 이동해도 지도에는 같은 지점으로 표시되었습니다.

    **원인** 모듈 라이브러리가 위도·경도를 7글자까지만 복사해, 경도가 소수점 셋째 자리(약 90 m 단위)까지만 남았습니다.

    **해결** 라이브러리의 복사 길이와 버퍼 크기를 늘려 소수점 여섯째 자리(약 0.1 m 단위)까지 받도록 수정했습니다.

!!! issue "데이터 수신 중 시뮬레이션 화면이 멈추는 문제"
    **문제** 데이터를 받는 동안 Isaac Sim 화면이 갱신되지 않았습니다.

    **원인** 수신 서버가 메인 흐름에서 동작해 시뮬레이션 루프로 넘어가지 못했습니다.

    **해결** 수신을 별도 스레드로 분리해 큐에 저장하고, 시뮬레이션 루프가 매 프레임 큐를 처리하도록 구조를 바꿨습니다.

!!! issue "속도 제어 시 끝단에서 멈추지 않는 문제"
    **문제** 속도 제어로 바꾼 뒤, 장치가 끝에 닿아도 모터가 계속 밀었습니다.

    **원인** 속도 제어 모드에는 위치 제한이 없습니다.

    **해결** 모터 전류가 정상 범위를 벗어나면 끝단 도달이나 걸림으로 판단하여 토크를 끄도록 했습니다.

## 자세한 기록

개발 과정 전체는 연구 노트에 정리해 두었습니다.

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/other/index.html">직선 다단 장치와 문 열기 모듈<span>배선, 제어 방식, 명령 구성</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/other/01-drone.html">드론 방사선 측정·위치 전송<span>데이터 흐름, 지도, Isaac Sim 시각화</span></a></li>
</ul>
