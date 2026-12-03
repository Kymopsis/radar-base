---
title: Using the level sensor tool
nav: Using the level tool
group: Level sensor
description: How to use the Kymopsis level sensor browser tool: connect over UART or RS-485, set range and blind zone, learn false echoes, read Modbus registers and export CSV.
---
# Using the level sensor tool

The [level sensor tool](/level/) runs entirely in your browser: nothing is uploaded. It needs desktop **Chrome or
Edge** (Web Serial). Without hardware, press **Demo data** to see how it works.

[[cards]]
- **Open the level sensor tool** | Desktop Chrome or Edge, no install. | /level/
- **Windows app instead** | Same functions, for PCs without Chrome or Edge. | https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest
[[/cards]]

![The level tool running its demo data: distance, echo curve with the peak marked, and the distance trend.](img/level-tool-demo.webp)

## First measurement over UART

1. Wire the board as in the [level sensor guide](level-sensor) and plug the USB-to-TTL adapter into the computer.
2. Open the tool, choose **UART · radar board**, 115200 baud, and press **Connect…**. Pick the adapter's serial port.
3. The distance appears in metres with min, max, mean and standard deviation. The echo curve shows each reflection;
   the tallest peak should be your surface.

## Measurement settings

| Setting | What it does |
|---|---|
| Blind zone | Echoes closer than this are ignored (default 0.06 m) |
| Max range | Farthest distance searched. A shorter range gives a finer echo curve: 0.04 m per bin up to 20 m, 0.16 m above |
| Sensor offset | Shifts the reported distance, for example to the tank flange |
| Interval | Time between measurements, 100 ms or more |
| Echo curve stream | Turn off when you only need the distance |

Press **Read all settings from device** after connecting to see what is stored on the board.

## False-echo learning

Fixed objects in a tank (ladders, weld seams, inlets) reflect too. Learning records them so they are ignored:

1. Empty the tank, or fill it to a known level below the region you learn.
2. On the **Learning** tab choose **Whole range**, a **Region**, or the **Remaining region**, then press **Learn false echoes**.
3. Switch **Show** to **False-echo curve** to check what was stored. Raise the threshold if small echoes still win.

## RS-485 Modbus (60 m complete unit)

Choose **RS-485 · Modbus RTU**, 9600 baud, 8N1, address 1, profile **Kymopsis 60 m complete unit**, then connect.
The tool polls distance, level and fill. Enter the vessel height to get level and fill from the distance.
The RS-485 mode is a plain Modbus RTU master: for another level transmitter, pick function 03 or 04, the word order
and the registers, or paste a JSON profile under **Custom registers**.

## Device tab and CSV

- **Device**: set the device address (1–247), the transmit level, read the signal strength, reboot or factory reset.
- **Export CSV** saves every reading with a timestamp; **Clear** starts a new series.

Problems? See the [user guide](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/user-guide.md) or write to support@kymopsis.com.
