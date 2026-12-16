---
title: Radar guides and browser tools
nav: Overview
description: Guides and browser tools for Kymopsis radar development kits: the 60 GHz Radar Base and the 80 GHz radar level sensor. Runs in your browser, no cloud.
---
# Radar guides and browser tools

Setup guides and in-browser tools for Kymopsis radar development kits: the **80 GHz radar level sensor** and the
**60 GHz presence & gesture radar** (presence, hand gestures, breathing). Everything runs in your browser or on your own network.

## Browser tools

[[cards]]
- **Level sensor tool** | Read distance, the echo curve and the settings of the 80 GHz level sensor over UART or RS-485 Modbus. | /level/
- **Radar Base web app** | Connect a 60 GHz Radar Base over USB, install the open firmware with one click, watch live results. | /app/
[[/cards]]

> Both tools use Web Serial: desktop Chrome or Edge. On a phone, read these guides, or open a Radar Base board over Wi-Fi.

## 80 GHz radar level sensor

A 76–81 GHz FMCW radar for non-contact liquid and solid level in tanks, silos, sumps and wells, with a blind zone of
6 cm. The level firmware is fixed; the kit is meant for level measurement inside closed tanks and vessels.

![80 GHz level kits in 3D: the 60 m board with horn and PTFE lens (left) and the 20 m board with its lens radome (right), each apart and assembled.](img/level-kits-3d.webp)

- **20 m kit**: radar board + lens radome, ±2 mm on our bench, 3.3 V UART (USB-to-TTL adapter included).
- **60 m complete unit**: large lens in a aluminium-alloy housing with display, ±4 mm, RS-485 Modbus RTU and 4–20 mA.
- **60 m developer kit**: the same board and large lens; you print the housing. 3.3 V UART.

[[cards]]
- **Level sensor guide** | Which version fits, wiring for UART and RS-485, what is in the box. | level-sensor
- **Using the level tool** | Connect, set the range, learn false echoes, read Modbus, export CSV. | level-tool
[[/cards]]

## 60 GHz presence & gesture radar (Radar Base)

Sense people, hand gestures and breathing with a 60 GHz radar, and see the results on your computer, phone or in Home Assistant. Radar Base is the ESP32-S3 board in the kit that makes this work.

Radar Base connects a 60 GHz mmWave radar module to your computer, your phone and your smart home.
The radar does the radar work on its own chip; Radar Base loads radar apps into it, turns their results into
one simple JSON format, and serves them over USB and Wi-Fi.

![60 GHz radar modules in 3D, same scale: the PCB-antenna board used with Radar Base (left) and the antenna-in-package module (right).](img/radar-boards-3d.webp)

[[cards]]
- **Getting started** | From the box to live results in about 15 minutes: presence, hand gestures, breathing (experimental, not medical). | getting-started
- **Use it in the browser over USB** | Plug in, open the web app in Chrome or Edge, done. No Wi-Fi needed. | usb
- **Put it on your home Wi-Fi** | Reach it at http://kymradar.local from any phone or computer at home. | wifi
- **Home Assistant and ESPHome** | MQTT auto-discovery, or the ESPHome component. | home-assistant
- **Build your own integration** | Read the results as JSON over USB or WebSocket from any program. | json-api
- **Downloads** | Radar Studio for Windows, open firmware, source code. | downloads
[[/cards]]

### How it fits together

[[diagram]]

| Part | What it does |
|---|---|
| Radar module | Runs the radar apps: each app does the whole signal chain on the radar and reports results |
| Radar Base (ESP32-S3) | Loads radar apps, translates results to JSON, streams raw data, serves the web app, joins your Wi-Fi |
| Web app | Pick a task, watch live results, change settings. Same app over Wi-Fi and over USB, in 11 languages |
| Your own code | Reads the JSON results over USB or WebSocket |
| Smart home | Home Assistant over MQTT (auto-discovery), ESPHome component |

### Tested hardware

| Hardware | Status |
|---|---|
| Kymopsis Radar Base dev kit | Tested. Works out of the box; board profile included |
| Kymopsis DIY build: ESP32-S3 DevKit and the 60 GHz radar module on its carrier, wired as in [Getting started](getting-started) | Tested. Works out of the box; board profile included |
| Other boards and radar modules | Untested. Check the pin assignment and the board profile yourself; the app then shows "Unknown board, angles not calibrated" |

### Open and dev-kit editions

| Feature | Open firmware | Dev-kit firmware |
|---|---|---|
| Run radar apps from the radar's memory, live views | Yes | Yes |
| JSON over USB and Wi-Fi, web app in 11 languages | Yes | Yes |
| Home Wi-Fi, hotspot fallback, Home Assistant (MQTT) | Yes | Yes |
| Raw-data stream, settings and self-test | Yes | Yes |
| Write an app into the radar's own flash, with backup | - | Yes |
| Batch flashing: PASS / FAIL, counter, CSV log | - | Yes |
| Board profile set at the factory | - | Yes |

## Radar calculators

Free browser calculators on kymopsis.com, with live plots and no sign-up:

| Question | Calculator |
|---|---|
| What range resolution and maximum range does an FMCW chirp give? | [FMCW radar calculator](https://kymopsis.com/tools/fmcw-radar-calculator/?utm_source=radar-site&utm_medium=docs&utm_campaign=calculators) |
| How far can a radar see a target, and with what SNR? | [Radar range equation calculator](https://kymopsis.com/tools/radar-range-equation-calculator/?utm_source=radar-site&utm_medium=docs&utm_campaign=calculators) |
| What beamwidth and field of view does an antenna array give? | [Radar angle resolution calculator](https://kymopsis.com/tools/radar-angle-resolution-calculator/?utm_source=radar-site&utm_medium=docs&utm_campaign=calculators) |

## Get the hardware

| Kit | Where |
|---|---|
| 80 GHz radar level sensor kit | [Product page](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| 60 GHz Radar Base dev kit | [Product page](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| Volume, pre-flashed modules or custom firmware | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

None of these tools needs a cloud account. Your radar data stays on your own devices.
