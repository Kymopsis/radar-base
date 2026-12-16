---
title: 80 GHz radar level sensor
nav: Level sensor guide
group: Level sensor
description: Kymopsis 80 GHz radar level sensor kit: versions, specs, wiring for 3.3 V UART and RS-485 Modbus RTU, and the free tools.
---
# 80 GHz radar level sensor

A 76–81 GHz FMCW radar that measures the distance to a liquid or solid surface without touching it: tanks, silos,
IBCs, sumps, wells and open channels. The board reports distance in metres, an echo curve and the signal strength;
the configuration tools run in Chrome or Edge and on Windows.

> Development kit for engineers, not a certified level transmitter. The level firmware is fixed (not
> reprogrammable) and the kit is meant for level measurement inside closed tanks and vessels.

## Which version

| | 20 m kit | 60 m complete unit | 60 m developer kit |
|---|---|---|---|
| What you get | Radar board, lens radome, USB-to-TTL adapter and wires | Board behind a large lens in a aluminium-alloy housing, built-in display | Same board and large lens; you print the housing from our STL |
| Range | 15 m typical, 20 m standard, up to 30 m with the lens | Up to 60 m | Depends on your housing and alignment |
| Accuracy (our bench) | ±2 mm | ±4 mm | - |
| Beam | 100° × 80° bare board, narrowed by the lens | 8° | 8° |
| Output | 3.3 V UART, 115200 baud | RS-485 Modbus RTU, 4–20 mA, display | 3.3 V UART, 115200 baud |
| Supply | 3.3 V, 135 mA typical (use a 1 A supply) | 22–24 VDC, 0.5 W max | 3.3 V |
| Mounting | Threaded lens radome | G1½ process thread, IP67 | G1½ lens thread |

![Real photos, left to right: 20 m kit, 60 m developer kit, 60 m complete unit.](img/level-versions-photo.webp)

Pick the 20 m kit for buckets, tanks and sumps a few metres deep where millimetres matter. Pick a 60 m version for
tall silos and wells, where the narrow beam keeps echoes off the walls.

## Wiring

**20 m kit and 60 m developer kit (UART).** Set the USB-to-TTL adapter to **3.3 V**, then wire:

| Adapter | Radar board |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3.3 V (or a separate 3.3 V supply, 1 A) | 3.3 V |

Settings: 115200 baud, 8N1. If nothing arrives, check that TX and RX are crossed and the adapter is at 3.3 V, not 5 V.

**60 m complete unit (RS-485).** Power the unit from 22–24 VDC (24 VDC nominal). Wire a USB-to-RS-485 adapter to
the left pair (485+, 485−) of the signal terminal block. Default: 9600 baud, 8N1, address 1. No reply: swap 485+ and 485−.
Distance, level and fill are 32-bit float input registers (Modbus function 04); the register map is in the
[protocol notes](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md). The 4–20 mA output
carries the level on its own terminal pair. Display menu (language, units, display mode): see the [display menu guide](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md).

The 60 m unit ships unpotted, so you can also open it and use the board UART for the full settings and echo curve.

## Tools and downloads

| Tool | What it is |
|---|---|
| [Level sensor tool](/level/) | Browser tool for desktop Chrome or Edge, no install. UART and RS-485 Modbus, demo data, CSV |
| [Windows app](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Same functions on Windows 10/11, no install |
| [User guide, protocol, datasheets](https://github.com/Kymopsis/radar-level-sensor-gui) | GitHub repository with the docs and PDF datasheets |

Next: [Using the level tool](level-tool).

## Mounting tips

![Why the lens matters: a bare board sends a wide beam (left); a horn and lens narrow it to about 8° (right), so tank walls and ladders return fewer false echoes.](img/beam-wide-vs-narrow-3d.webp)

- Mount the sensor perpendicular to the surface, away from the inlet stream and the tank wall.
- Keep ladders, agitators and weld seams out of the beam where you can, then run false-echo learning for the rest.
- Measure the empty tank first and keep the echo curve as a reference.

Buy the kit or ask for volume: [product page](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) ·
[Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
