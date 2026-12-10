---
title: 출입문 개방 장치 · 드론 방사선 측정
nav: 출입문 개방 장치 · 드론 측정
org: 한국원자력연구원 로봇응용연구실
thumb: radiation-map.png
summary: 원전 출입문을 열고 고정하는 로봇 장치를 ESP32와 다이나믹셀로 만들고(학회 포스터 공저), 드론에 단 방사선 계수기 값을 LTE로 보내 지도와 Isaac Sim에 표시했다.
tags: ESP32, Arduino, Dynamixel, RS-485, LTE, GPS, PyQt5, Isaac Sim
toc: true
---

!!! summary "한 줄 요약"
    연구실에서 맡은 작은 장치 두 가지다. 하나는 **원전 내부 출입문을 열고 고정하는 로봇 장치**의 직선 다단 구동부와 문 열기·후크 모듈 제어, 다른 하나는 **드론에 단 방사선 계수기 값과 GPS 위치를 LTE로 보내** 지도와 Isaac Sim에 색으로 표시하는 측정 시스템이다.

## 출입문 개방 장치

| 항목 | 내용 |
|---|---|
| 기간 | 2024.03 – 2024.12 |
| 발표 | 2024 한국원자력학회 춘계학술발표회 포스터 "Development of a Door Opening Device for Mobile Robots" (공저) |
| 구성 | ESP32 + 다이나믹셀 X 시리즈 + MAX485(RS-485 변환), MightyZap 선형 액추에이터 |

- **직선 다단 장치**: 다이나믹셀 하나로 여러 단이 직선으로 늘어나고 줄어드는 장치를 스위치로 제어. 처음에는 전류로 끝단을 감지해 원점을 잡고 **위치 제어**로, 나중에는 원점 없이 **속도 제어 + 전류 감시**로 끝단과 걸림을 감지해 토크를 끄도록 바꿨다.
- **문 열기·후크 모듈**: ESP32를 Wi-Fi TCP 서버로 만들어 `ext`, `door_h_r`, `grip`, `hook` 같은 한 줄 명령으로 팔 뻗기, 손잡이 돌리기, 붙잡기, 문고리 걸기를 수행. 다이나믹셀과 MightyZap이 같은 RS-485 버스를 공유.

## 드론 방사선 측정 · 위치 전송

| 단계 | 한 일 |
|---|---|
| 측정 | GM 계수기 펄스를 Arduino 인터럽트로 세고, 60초 이동 창으로 1초마다 CPM 갱신 |
| 위치·전송 | SIM7000E 모듈로 GPS 위경도를 받고 LTE TCP로 서버에 전송 |
| 지도 표시 | PyQt5 수신 프로그램이 OpenStreetMap(folium)에 CPM을 색(파랑 → 빨강)으로 표시 |
| 3D 시각화 | 연구실 건물을 SolidWorks로 모델링해 Isaac Sim에 띄우고, 위경도를 ENU 좌표로 바꿔 측정점을 3D 구로 표시 |
| 케이스 | 3D 프린팅 2층 구조 (1층 GM 계수기, 2층 LTE 모듈·배터리) |

<div class="gallery">
<figure><img src="assets/radiation-map.png" alt="지도에 찍은 측정 위치"><figcaption>LTE로 받은 측정 위치를 지도에 표시 (점 색 = CPM)</figcaption></figure>
<figure><img src="assets/isaac-cpm.png" alt="Isaac Sim 측정점 시각화"><figcaption>Isaac Sim에서 건물 위에 띄운 측정점 (시험용 데이터)</figcaption></figure>
<figure><img src="assets/drone-case.png" alt="드론 측정 장치 케이스"><figcaption>3D 프린팅 측정 장치 케이스</figcaption></figure>
</div>

## 문제 해결

!!! issue "GPS 위경도의 소수점 자리가 잘림"
    **문제** 드론이 수십 m 움직여도 지도에서는 같은 점으로 찍혔다.

    **원인** 모듈 라이브러리가 위도·경도를 7글자씩만 복사해, 경도가 소수점 셋째 자리(약 90 m)까지만 남았다.

    **해결** 복사 길이와 버퍼를 늘려 소수점 여섯째 자리(약 0.1 m)까지 받게 고쳤다.

!!! issue "데이터를 받는 동안 시뮬레이션 화면이 멈춤"
    **문제** 송신 쪽이 연결해 있는 동안 Isaac Sim 화면이 갱신되지 않았다.

    **원인** 소켓 서버가 메인 흐름에서 돌아 시뮬레이션 루프로 넘어가지 못했다.

    **해결** 수신을 별도 스레드로 옮겨 큐에 넣고, 시뮬레이션 루프가 매 프레임 큐를 비우며 구를 만들게 했다.

!!! issue "속도 제어에는 위치 한계가 없음"
    **문제** 원점이 필요 없는 속도 제어로 바꾸자, 끝에 닿은 뒤에도 모터가 계속 밀었다.

    **원인** 속도 제어 모드에는 위치 한계가 없다.

    **해결** 현재 전류가 정한 범위를 벗어나면 끝단이나 걸림으로 보고 토크를 끄게 했다.

## 자세한 기록

<ul class="note-links">
<li><a href="https://seosangryeong.github.io/Kaeri_note/other/index.html">직선 다단 장치와 문 열기 모듈<span>배선, 제어 방식, 명령 목록</span></a></li>
<li><a href="https://seosangryeong.github.io/Kaeri_note/other/01-drone.html">드론 방사선 측정·위치 전송<span>데이터 흐름, 지도, Isaac Sim 시각화</span></a></li>
</ul>
