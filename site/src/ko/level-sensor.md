---
title: 80 GHz 레이더 레벨 센서
nav: 레벨 센서 가이드
group: Level sensor
description: Kymopsis 80 GHz 레이더 레벨 센서 키트: 버전, 사양, 3.3 V UART와 RS-485 Modbus RTU 배선, 무료 도구.
---
# 80 GHz 레이더 레벨 센서

액체나 고체 표면까지의 거리를 비접촉으로 재는 76–81 GHz FMCW 레이더입니다. 탱크, 사일로, IBC, 집수정, 우물, 개수로에 씁니다. 보드는 미터 단위 거리, 에코 곡선, 신호 세기를 출력하고, 설정 도구는 Chrome이나 Edge, Windows에서 실행됩니다.

> 엔지니어용 개발 키트이며 인증된 레벨 트랜스미터가 아닙니다. 레벨 펌웨어는 고정되어 있고(재프로그래밍 불가), 키트는 밀폐된 탱크와 용기 내부의 레벨 측정용입니다.

## 어떤 버전을 고를까

| | 20 m 키트 | 60 m 완제품 | 60 m 개발자 키트 |
|---|---|---|---|
| 구성 | 레이더 보드, 렌즈 레이돔, USB-TTL 어댑터와 배선 | 대형 렌즈 뒤의 보드, 알루미늄 합금 하우징, 디스플레이 내장 | 같은 보드와 대형 렌즈, 하우징은 제공하는 STL로 직접 프린트 |
| 범위 | 일반 15 m, 표준 20 m, 렌즈 사용 시 최대 30 m | 최대 60 m | 하우징과 정렬에 따라 다름 |
| 정확도(자체 측정) | ±2 mm | ±4 mm | - |
| 빔 | 보드 단독 100° × 80°, 렌즈로 좁힘 | 8° | 8° |
| 출력 | 3.3 V UART, 115200 baud | RS-485 Modbus RTU, 4–20 mA, 디스플레이 | 3.3 V UART, 115200 baud |
| 전원 | 3.3 V, 일반 135 mA(1 A 전원 사용) | 22–24 VDC, 최대 0.5 W | 3.3 V |
| 설치 | 나사형 렌즈 레이돔 | G1½ 프로세스 나사, IP67 | G1½ 렌즈 나사 |

![실물 사진, 왼쪽부터: 20 m 키트, 60 m 개발 키트, 60 m 완제품.](img/level-versions-photo.webp)

깊이 몇 미터의 통, 탱크, 집수정에서 밀리미터가 중요하면 20 m 키트를, 높은 사일로와 우물에는 좁은 빔으로 벽 에코를 피하는 60 m 버전을 고르세요.

## 배선

**20 m 키트와 60 m 개발자 키트(UART).** USB-TTL 어댑터를 **3.3 V**로 설정한 뒤 배선합니다:

| 어댑터 | 레이더 보드 |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3.3 V(또는 별도 3.3 V, 1 A 전원) | 3.3 V |

설정: 115200 baud, 8N1. 데이터가 오지 않으면 TX와 RX가 교차되었는지, 어댑터가 5 V가 아닌 3.3 V인지 확인하세요.

**60 m 완제품(RS-485).** 22–24 VDC(정격 24 VDC)로 전원을 공급합니다. USB-RS-485 어댑터를 신호 단자대 왼쪽 한 쌍(485+, 485−)에 연결합니다. 기본값: 9600 baud, 8N1, 주소 1. 응답이 없으면 485+와 485−를 바꿉니다. 거리, 레벨, 충전율은 32비트 부동소수점 입력 레지스터(Modbus 기능 04)이며 레지스터 표는 [프로토콜 문서](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md)에 있습니다. 4–20 mA 출력은 별도 단자 쌍으로 레벨을 내보냅니다. 디스플레이 메뉴(언어, 단위, 표시 모드)는 [디스플레이 메뉴 가이드](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md)(영어)를 참고하세요.

60 m 완제품은 포팅하지 않은 상태로 출고되므로, 하우징을 열고 보드 UART로 전체 설정과 에코 곡선도 쓸 수 있습니다.

## 도구와 다운로드

| 도구 | 설명 |
|---|---|
| [레벨 센서 도구](/level/) | 데스크톱 Chrome / Edge용 브라우저 도구, 설치 불필요. UART와 RS-485 Modbus, 데모 데이터, CSV |
| [Windows 앱](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Windows 10/11에서 같은 기능, 설치 불필요 |
| [사용자 가이드, 프로토콜, 데이터시트](https://github.com/Kymopsis/radar-level-sensor-gui) | 문서와 PDF 데이터시트가 있는 GitHub 저장소 |

다음: [레벨 센서 도구 사용법](level-tool)

## 설치 팁

![렌즈가 중요한 이유: 보드만으로는 빔이 넓고(왼쪽), 혼과 렌즈를 달면 약 8°로 좁아져(오른쪽) 탱크 벽과 사다리의 거짓 에코가 줄어듭니다.](img/beam-wide-vs-narrow-3d.webp)

- 센서는 표면에 수직으로, 유입 흐름과 탱크 벽에서 떨어뜨려 설치합니다.
- 사다리, 교반기, 용접선은 가능한 빔 밖에 두고, 나머지는 허위 에코 학습으로 처리합니다.
- 먼저 빈 탱크를 측정해 에코 곡선을 기준으로 남겨 두세요.

키트 구입 또는 대량 문의: [제품 페이지](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
