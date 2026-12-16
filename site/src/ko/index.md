---
title: 레이더 가이드와 브라우저 도구
nav: 개요
description: Kymopsis 레이더 개발 키트용 가이드와 브라우저 도구: 60 GHz Radar Base와 80 GHz 레이더 레벨 센서. 브라우저에서 실행, 클라우드 불필요.
---
# 레이더 가이드와 브라우저 도구

Kymopsis 레이더 개발 키트의 설정 가이드와 브라우저 도구입니다: **80 GHz 레이더 레벨 센서**와 **60 GHz 재실 감지·제스처 레이더**(재실 감지, 손동작, 호흡). 모든 것이 브라우저나 사용자의 네트워크 안에서 실행됩니다.

## 브라우저 도구

[[cards]]
- **레벨 센서 도구** | UART 또는 RS-485 Modbus로 80 GHz 레벨 센서의 거리, 에코 곡선, 설정을 읽습니다. | /level/
- **Radar Base 웹 앱** | 60 GHz Radar Base를 USB로 연결하고, 오픈 펌웨어를 원클릭으로 설치하고, 실시간 결과를 봅니다. | /app/
[[/cards]]

> 두 도구 모두 Web Serial을 사용합니다: 데스크톱 Chrome 또는 Edge가 필요합니다. 휴대폰에서는 이 가이드를 읽거나 Wi-Fi로 Radar Base 보드를 여세요.

## 80 GHz 레이더 레벨 센서

76–81 GHz FMCW 레이더로 탱크, 사일로, 집수정, 우물의 액체나 고체 레벨을 비접촉으로 측정합니다. 불감대는 6 cm입니다. 레벨 펌웨어는 고정되어 있으며, 키트는 밀폐된 탱크와 용기 내부의 레벨 측정용입니다.

![80 GHz 레벨 센서 키트 3D: 왼쪽은 혼과 PTFE 렌즈를 단 60 m 보드, 오른쪽은 렌즈 레이돔을 단 20 m 보드. 분해 상태와 조립 상태.](img/level-kits-3d.webp)

- **20 m 키트**: 레이더 보드 + 렌즈 레이돔, 자체 측정 ±2 mm, 3.3 V UART(USB-TTL 어댑터 포함).
- **60 m 완제품**: 디스플레이가 있는 알루미늄 합금 하우징에 대형 렌즈, ±4 mm, RS-485 Modbus RTU와 4–20 mA.
- **60 m 개발자 키트**: 같은 보드와 대형 렌즈, 하우징은 직접 3D 프린트. 3.3 V UART.

[[cards]]
- **레벨 센서 가이드** | 어떤 버전을 고를지, UART와 RS-485 배선, 구성품. | level-sensor
- **레벨 센서 도구 사용법** | 연결, 범위 설정, 허위 에코 학습, Modbus 읽기, CSV 내보내기. | level-tool
[[/cards]]

## 60 GHz 재실 감지·제스처 레이더 (Radar Base)

60 GHz 레이더로 사람의 유무, 손동작, 호흡을 감지하고 결과를 컴퓨터, 휴대폰, Home Assistant에서 볼 수 있습니다. Radar Base는 이를 담당하는 키트의 ESP32-S3 보드입니다.

Radar Base는 60 GHz 밀리미터파 레이더 모듈을 컴퓨터, 휴대폰, 스마트홈에 연결합니다.
레이더 연산은 레이더 자체 칩이 처리합니다. Radar Base는 레이더 앱을 불러오고, 그 결과를 하나의 간단한 JSON 형식으로 바꿔
USB와 Wi-Fi로 제공합니다.

![60 GHz 레이더 모듈 3D (같은 축척): 왼쪽은 Radar Base에 쓰는 PCB 안테나 보드, 오른쪽은 AiP(안테나 인 패키지) 모듈.](img/radar-boards-3d.webp)

[[cards]]
- **시작하기** | 개봉부터 실시간 결과까지 약 15분: 재실 감지, 손동작, 호흡(실험적 기능, 의료용 아님). | getting-started
- **USB로 브라우저에서 사용** | 연결하고 Chrome이나 Edge에서 웹 앱을 열면 끝. Wi-Fi 불필요. | usb
- **집 Wi-Fi에 연결** | 집 안의 휴대폰이나 컴퓨터에서 http://kymradar.local 로 접속합니다. | wifi
- **Home Assistant와 ESPHome** | MQTT 자동 검색 또는 ESPHome 컴포넌트. | home-assistant
- **나만의 연동 만들기** | USB 또는 WebSocket으로 어떤 프로그램에서든 JSON 결과를 읽습니다. | json-api
- **다운로드** | Windows용 Radar Studio, 오픈 펌웨어, 소스 코드. | downloads
[[/cards]]

### 전체 구성

[[diagram]]

| 구성 요소 | 하는 일 |
|---|---|
| 레이더 모듈 | 레이더 앱을 실행합니다. 각 앱이 신호 처리 전체를 레이더 안에서 수행하고 결과를 보고합니다 |
| Radar Base (ESP32-S3) | 레이더 앱을 불러오고, 결과를 JSON으로 변환하고, 원시 데이터를 스트리밍하고, 웹 앱을 제공하고, Wi-Fi에 연결합니다 |
| 웹 앱 | 작업을 고르고, 실시간 결과를 보고, 설정을 바꿉니다. Wi-Fi와 USB에서 같은 앱이며 11개 언어를 지원합니다 |
| 직접 만든 코드 | USB나 WebSocket으로 JSON 결과를 읽습니다 |
| 스마트홈 | MQTT로 Home Assistant(자동 검색), ESPHome 컴포넌트 |

### 테스트된 하드웨어

| 하드웨어 | 상태 |
|---|---|
| Kymopsis Radar Base 개발 키트 | 테스트 완료. 바로 사용 가능하며 보드 프로필이 포함되어 있습니다 |
| Kymopsis DIY 구성: ESP32-S3 DevKit과 캐리어 보드의 60 GHz 레이더 모듈, [시작하기](getting-started)대로 배선 | 테스트 완료. 바로 사용 가능하며 보드 프로필이 포함되어 있습니다 |
| 기타 보드와 레이더 모듈 | 테스트하지 않음. 핀 배정과 보드 프로필을 직접 확인하세요. 이 경우 앱에 "알 수 없는 보드, 각도 미보정"이 표시됩니다 |

### 오픈 버전과 개발 키트 버전

| 기능 | 오픈 펌웨어 | 개발 키트 펌웨어 |
|---|---|---|
| 레이더 메모리에서 레이더 앱 실행, 실시간 보기 | 예 | 예 |
| USB와 Wi-Fi를 통한 JSON, 11개 언어의 웹 앱 | 예 | 예 |
| 가정용 Wi-Fi, 핫스팟 대체, Home Assistant(MQTT) | 예 | 예 |
| 원시 데이터 스트림, 설정, 자가 테스트 | 예 | 예 |
| 앱을 레이더 자체 플래시에 기록(백업 포함) | - | 예 |
| 일괄 기록: PASS / FAIL, 카운터, CSV 로그 | - | 예 |
| 공장에서 보드 프로필 설정 | - | 예 |

## 하드웨어 구입

| 키트 | 구입처 |
|---|---|
| 80 GHz 레이더 레벨 센서 키트 | [제품 페이지](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| 60 GHz Radar Base 개발 키트 | [제품 페이지](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| 대량, 사전 플래싱 모듈 또는 맞춤 펌웨어 | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

이 도구들은 클라우드 계정이 필요 없습니다. 레이더 데이터는 사용자의 기기에만 남습니다.
