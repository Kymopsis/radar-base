---
title: Radar-Anleitungen und Browser-Tools
nav: Übersicht
description: Anleitungen und Browser-Tools für Kymopsis-Radar-Entwicklungskits: 60-GHz-Radar-Base und 80-GHz-Radar-Füllstandssensor. Läuft im Browser, ohne Cloud.
---
# Radar-Anleitungen und Browser-Tools

Einrichtungsanleitungen und Browser-Tools für Kymopsis-Radar-Entwicklungskits: den **80-GHz-Radar-Füllstandssensor** und die **60-GHz-Radar-Base** (Anwesenheit, Handgesten, Atmung). Alles läuft in Ihrem Browser oder in Ihrem eigenen Netzwerk.

## Browser-Tools

[[cards]]
- **Füllstand-Tool** | Abstand, Echokurve und Einstellungen des 80-GHz-Füllstandssensors über UART oder RS-485 Modbus lesen. | /level/
- **Radar-Base-Web-App** | Eine 60-GHz-Radar-Base per USB verbinden, die offene Firmware mit einem Klick installieren, Live-Ergebnisse ansehen. | /app/
[[/cards]]

> Beide Tools nutzen Web Serial: Chrome oder Edge auf dem Desktop. Auf dem Smartphone diese Anleitungen lesen oder eine Radar-Base-Platine über WLAN öffnen.

## 80-GHz-Radar-Füllstandssensor

Ein 76–81-GHz-FMCW-Radar für die berührungslose Füllstandsmessung von Flüssigkeiten und Schüttgütern in Tanks, Silos, Schächten und Brunnen, mit 6 cm Blockdistanz. Die Füllstand-Firmware ist fest; das Kit ist für Füllstandsmessung in geschlossenen Tanks und Behältern gedacht.

![80-GHz-Füllstandkits in 3D: links die 60-m-Platine mit Horn und PTFE-Linse, rechts die 20-m-Platine mit Linsenradom, jeweils zerlegt und montiert.](img/level-kits-3d.webp)

- **20-m-Kit**: Radarplatine + Linsen-Radom, ±2 mm auf unserem Prüfstand, 3,3-V-UART (USB-TTL-Adapter dabei).
- **60-m-Komplettgerät**: große Linse im Aluminiumgehäuse mit Display, ±4 mm, RS-485 Modbus RTU und 4–20 mA.
- **60-m-Entwicklerkit**: dieselbe Platine und große Linse; das Gehäuse drucken Sie selbst. 3,3-V-UART.

[[cards]]
- **Füllstand-Anleitung** | Welche Version passt, Verdrahtung für UART und RS-485, Lieferumfang. | level-sensor
- **Füllstand-Tool verwenden** | Verbinden, Messbereich einstellen, Störechos lernen, Modbus lesen, CSV exportieren. | level-tool
[[/cards]]

## 60-GHz-Radar für Anwesenheit und Gesten (Radar Base)

Erkennen Sie Personen, Handgesten und Atmung mit einem 60-GHz-Radar und sehen Sie die Ergebnisse auf Computer, Handy oder in Home Assistant. Radar Base ist die ESP32-S3-Platine im Kit, die das möglich macht.

Radar Base verbindet ein 60-GHz-mmWave-Radarmodul mit Ihrem Computer, Ihrem Handy und Ihrem Smart Home.
Die Radararbeit erledigt das Radar auf seinem eigenen Chip; Radar Base lädt Radar-Apps hinein, wandelt deren
Ergebnisse in ein einfaches JSON-Format um und stellt sie über USB und Wi-Fi bereit.

![60-GHz-Radarmodule in 3D, gleicher Maßstab: links die Platine mit PCB-Antenne für Radar Base, rechts das Modul mit Antenna-in-Package.](img/radar-boards-3d.webp)

[[cards]]
- **Erste Schritte** | In etwa 15 Minuten vom Karton zu Live-Ergebnissen: Anwesenheit, Handgesten, Atmung (experimentell, nicht medizinisch). | getting-started
- **Im Browser über USB** | Einstecken, die Web-App in Chrome oder Edge öffnen, fertig. Kein WLAN nötig. | usb
- **Ins Heim-WLAN bringen** | Unter http://kymradar.local von jedem Smartphone oder Computer zu Hause erreichbar. | wifi
- **Home Assistant und ESPHome** | MQTT-Auto-Discovery oder die ESPHome-Komponente. | home-assistant
- **Eigene Integration bauen** | Die Ergebnisse als JSON über USB oder WebSocket aus jedem Programm lesen. | json-api
- **Downloads** | Radar Studio für Windows, offene Firmware, Quellcode. | downloads
[[/cards]]

### So passt alles zusammen

[[diagram]]

| Teil | Was es tut |
|---|---|
| Radarmodul | Führt die Radar-Apps aus: Jede App erledigt die ganze Signalkette im Radar und meldet Ergebnisse |
| Radar Base (ESP32-S3) | Lädt Radar-Apps, übersetzt Ergebnisse in JSON, streamt Rohdaten, stellt die Web-App bereit, verbindet sich mit Ihrem Wi-Fi |
| Web-App | Aufgabe wählen, Live-Ergebnisse ansehen, Einstellungen ändern. Dieselbe App über Wi-Fi und USB, in 11 Sprachen |
| Ihr eigener Code | Liest die JSON-Ergebnisse über USB oder WebSocket |
| Smart Home | Home Assistant über MQTT (automatische Erkennung), ESPHome-Komponente |

### Getestete Hardware

| Hardware | Status |
|---|---|
| Kymopsis-Radar-Base-Dev-Kit | Getestet. Funktioniert direkt; Board-Profil enthalten |
| Kymopsis-DIY-Aufbau: ESP32-S3 DevKit und das 60-GHz-Radarmodul auf seinem Träger, verdrahtet wie in [Erste Schritte](getting-started) | Getestet. Funktioniert direkt; Board-Profil enthalten |
| Andere Boards und Radarmodule | Ungetestet. Prüfen Sie Pinbelegung und Board-Profil selbst; die App zeigt dann „Unbekanntes Board, Winkel nicht kalibriert“ |

### Offene Edition und Dev-Kit-Edition

| Funktion | Offene Firmware | Dev-Kit-Firmware |
|---|---|---|
| Radar-Apps aus dem Speicher des Radars ausführen, Live-Ansichten | Ja | Ja |
| JSON über USB und Wi-Fi, Web-App in 11 Sprachen | Ja | Ja |
| Heim-Wi-Fi, Hotspot-Rückfall, Home Assistant (MQTT) | Ja | Ja |
| Rohdatenstrom, Einstellungen und Selbsttest | Ja | Ja |
| App in den eigenen Flash des Radars schreiben, mit Sicherung | - | Ja |
| Stapel-Flashen: PASS / FAIL, Zähler, CSV-Protokoll | - | Ja |
| Board-Profil ab Werk eingestellt | - | Ja |

## Hardware kaufen

| Kit | Wo |
|---|---|
| 80-GHz-Radar-Füllstandssensor-Kit | [Produktseite](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| 60-GHz-Radar-Base-Entwicklungskit | [Produktseite](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| Stückzahlen, vorgeflashte Module oder eigene Firmware | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

Keines dieser Tools braucht ein Cloud-Konto. Ihre Radardaten bleiben auf Ihren eigenen Geräten.
