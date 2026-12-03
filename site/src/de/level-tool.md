---
title: Das Füllstand-Tool verwenden
nav: Füllstand-Tool verwenden
group: Level sensor
description: So nutzen Sie das Kymopsis-Füllstand-Browser-Tool: über UART oder RS-485 verbinden, Messbereich und Blockdistanz einstellen, Störechos lernen, Modbus-Register lesen und CSV exportieren.
---
# Das Füllstand-Tool verwenden

Das [Füllstand-Tool](/level/) läuft vollständig in Ihrem Browser; es wird nichts hochgeladen. Es braucht **Chrome oder Edge** am Desktop (Web Serial). Ohne Hardware zeigt **Demodaten**, wie es funktioniert.

[[cards]]
- **Füllstand-Tool öffnen** | Chrome oder Edge am Desktop, ohne Installation. | /level/
- **Stattdessen die Windows-App** | Dieselben Funktionen, für PCs ohne Chrome oder Edge. | https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest
[[/cards]]

![Das Füllstand-Tool mit Demodaten: Abstand, Echokurve mit markiertem Peak und Abstandsverlauf.](img/level-tool-demo.webp)

## Erste Messung über UART

1. Die Platine wie in der [Füllstand-Anleitung](level-sensor) verdrahten und den USB-TTL-Adapter am Computer anstecken.
2. Das Tool öffnen, **UART · Radarplatine** und 115200 Baud wählen, **Verbinden…** drücken und den seriellen Port des Adapters auswählen.
3. Der Abstand erscheint in Metern mit Minimum, Maximum, Mittelwert und Standardabweichung. Die Echokurve zeigt jede Reflexion; die höchste Spitze sollte Ihre Oberfläche sein.

## Messeinstellungen

| Einstellung | Wirkung |
|---|---|
| Blockdistanz | Näher liegende Echos werden ignoriert (Standard 0,06 m) |
| Max. Messbereich | Größter gesuchter Abstand. Ein kürzerer Bereich gibt eine feinere Echokurve: 0,04 m pro Bin bis 20 m, darüber 0,16 m |
| Sensor-Offset | Verschiebt den gemeldeten Abstand, z. B. auf den Tankflansch |
| Intervall | Zeit zwischen Messungen, mindestens 100 ms |
| Echokurve streamen | Abschalten, wenn nur der Abstand gebraucht wird |

Nach dem Verbinden **Alle Einstellungen vom Gerät lesen** drücken, um die gespeicherten Werte zu sehen.

## Störecho-Lernen

Feste Einbauten im Tank (Leitern, Schweißnähte, Zuläufe) reflektieren ebenfalls. Beim Lernen werden sie erfasst und ignoriert:

1. Den Tank leeren oder auf einen bekannten Füllstand unterhalb des gelernten Bereichs bringen.
2. Im Reiter **Lernen** **Ganzer Bereich**, **Bereich** oder **Restbereich** wählen, dann **Störechos lernen** drücken.
3. **Anzeigen** auf **Störechokurve** stellen, um das Gespeicherte zu prüfen. Gewinnen kleine Echos noch, die Schwelle erhöhen.

## RS-485 Modbus (60-m-Komplettgerät)

**RS-485 · Modbus RTU**, 9600 Baud, 8N1, Adresse 1 und das Profil **Kymopsis 60 m complete unit** wählen, dann verbinden. Das Tool fragt Abstand, Füllstand und Füllgrad ab. Mit der Behälterhöhe berechnet es Füllstand und Füllgrad aus dem Abstand. Der RS-485-Modus ist ein einfacher Modbus-RTU-Master: Für andere Füllstandsmessumformer Funktion 03 oder 04, die Wortreihenfolge und die Register wählen oder ein JSON-Profil unter **Eigene Register** einfügen.

## Reiter Gerät und CSV

- **Gerät**: Geräteadresse (1–247) und Sendestufe einstellen, Signalstärke lesen, neu starten oder auf Werkseinstellungen zurücksetzen.
- **CSV exportieren** speichert jeden Messwert mit Zeitstempel; **Leeren** beginnt eine neue Reihe.

Probleme? Siehe das [Benutzerhandbuch](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/user-guide.md) oder schreiben Sie an support@kymopsis.com.
