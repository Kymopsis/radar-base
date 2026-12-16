---
title: 80-GHz-Radar-Füllstandssensor
nav: Füllstand-Anleitung
group: Level sensor
description: Kymopsis-80-GHz-Radar-Füllstandssensor-Kit: Versionen, Daten, Verdrahtung für 3,3-V-UART und RS-485 Modbus RTU sowie die kostenlosen Tools.
---
# 80-GHz-Radar-Füllstandssensor

Ein 76–81-GHz-FMCW-Radar, das den Abstand zu einer Flüssigkeits- oder Schüttgutoberfläche berührungslos misst: Tanks, Silos, IBCs, Schächte, Brunnen und offene Gerinne. Die Platine liefert den Abstand in Metern, eine Echokurve und die Signalstärke; die Konfigurations-Tools laufen in Chrome oder Edge und unter Windows.

> Entwicklungskit für Ingenieure, kein zertifizierter Füllstandsmessumformer. Die Füllstand-Firmware ist fest (nicht umprogrammierbar); das Kit ist für die Füllstandsmessung in geschlossenen Tanks und Behältern gedacht.

## Welche Version

| | 20-m-Kit | 60-m-Komplettgerät | 60-m-Entwicklerkit |
|---|---|---|---|
| Inhalt | Radarplatine, Linsen-Radom, USB-TTL-Adapter und Kabel | Platine hinter großer Linse im Aluminiumgehäuse, eingebautes Display | Dieselbe Platine und große Linse; Gehäuse aus unserer STL selbst drucken |
| Reichweite | 15 m typisch, 20 m Standard, bis 30 m mit Linse | Bis 60 m | Hängt von Gehäuse und Ausrichtung ab |
| Genauigkeit (unser Prüfstand) | ±2 mm | ±4 mm | - |
| Strahl | 100° × 80° ohne Linse, durch die Linse enger | 8° | 8° |
| Ausgang | 3,3-V-UART, 115200 Baud | RS-485 Modbus RTU, 4–20 mA, Display | 3,3-V-UART, 115200 Baud |
| Versorgung | 3,3 V, typ. 135 mA (Netzteil mit 1 A verwenden) | 22–24 VDC, max. 0,5 W | 3,3 V |
| Montage | Linsen-Radom mit Gewinde | G1½-Prozessgewinde, IP67 | G1½-Linsengewinde |

![Echte Fotos, von links: 20-m-Kit, 60-m-Entwicklerkit, 60-m-Komplettgerät.](img/level-versions-photo.webp)

Das 20-m-Kit passt zu Eimern, Tanks und Schächten von wenigen Metern Tiefe, wo Millimeter zählen. Für hohe Silos und Brunnen eine 60-m-Version wählen: Der schmale Strahl hält Echos von den Wänden fern.

## Verdrahtung

**20-m-Kit und 60-m-Entwicklerkit (UART).** Den USB-TTL-Adapter auf **3,3 V** stellen, dann verdrahten:

| Adapter | Radarplatine |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3,3 V (oder separates 3,3-V-Netzteil, 1 A) | 3,3 V |

Einstellungen: 115200 Baud, 8N1. Kommt nichts an, prüfen, ob TX und RX gekreuzt sind und der Adapter auf 3,3 V statt 5 V steht.

**60-m-Komplettgerät (RS-485).** Mit 22–24 VDC (24 VDC nominal) versorgen. Einen USB-RS-485-Adapter an das linke Paar (485+, 485−) der Signalklemmleiste anschließen. Standard: 9600 Baud, 8N1, Adresse 1. Keine Antwort: 485+ und 485− tauschen. Abstand, Füllstand und Füllgrad sind 32-Bit-Float-Input-Register (Modbus-Funktion 04); die Registertabelle steht in den [Protokollnotizen](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md). Der 4–20-mA-Ausgang gibt den Füllstand an einem eigenen Klemmenpaar aus. Anzeigemenü (Sprache, Einheiten, Anzeigemodus): siehe die [Anleitung zum Anzeigemenü](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md) (englisch).

Das 60-m-Gerät wird unvergossen geliefert; Sie können es also öffnen und über den Platinen-UART alle Einstellungen und die Echokurve nutzen.

## Tools und Downloads

| Tool | Was es ist |
|---|---|
| [Füllstand-Tool](/level/) | Browser-Tool für Chrome oder Edge am Desktop, ohne Installation. UART und RS-485 Modbus, Demodaten, CSV |
| [Windows-App](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Dieselben Funktionen unter Windows 10/11, ohne Installation |
| [Benutzerhandbuch, Protokoll, Datenblätter](https://github.com/Kymopsis/radar-level-sensor-gui) | GitHub-Repository mit der Dokumentation und PDF-Datenblättern |

Weiter: [Füllstand-Tool verwenden](level-tool).

## Montagetipps

![Warum die Linse zählt: Die nackte Platine strahlt breit (links); Horn und Linse bündeln auf etwa 8° (rechts), so liefern Tankwände und Leitern weniger Störechos.](img/beam-wide-vs-narrow-3d.webp)

- Den Sensor senkrecht zur Oberfläche montieren, weg vom Zulaufstrahl und von der Tankwand.
- Leitern, Rührwerke und Schweißnähte möglichst aus dem Strahl halten, den Rest per Störecho-Lernen ausblenden.
- Zuerst den leeren Tank messen und die Echokurve als Referenz aufheben.

Kit kaufen oder Stückzahlen anfragen: [Produktseite](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
