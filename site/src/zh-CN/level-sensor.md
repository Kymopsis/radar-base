---
title: 80 GHz 雷达液位计
nav: 液位计指南
group: Level sensor
description: Kymopsis 80 GHz 雷达液位计套件：版本、参数、3.3 V UART 与 RS-485 Modbus RTU 接线，以及免费工具。
---
# 80 GHz 雷达液位计

76–81 GHz FMCW 雷达，非接触测量到液面或料面的距离：储罐、料仓、IBC 吨桶、集水坑、井和明渠。雷达板输出以米为单位的距离、回波曲线和信号强度；配置工具可以在 Chrome 或 Edge 里运行，也有 Windows 版。

> 面向工程师的开发套件，不是经过认证的液位变送器。液位固件是固定的（不可重新烧录），套件用于封闭储罐和容器内的液位测量。

## 选哪个版本

| | 20 m 套件 | 60 m 整机 | 60 m 开发者套件 |
|---|---|---|---|
| 包含 | 雷达板、透镜天线罩、USB 转 TTL 模块和连接线 | 雷达板装在大透镜后面，铝合金外壳，自带显示屏 | 同样的雷达板和大透镜，外壳用我们提供的 STL 自己打印 |
| 量程 | 典型 15 m，标准 20 m，加透镜最远 30 m | 最远 60 m | 取决于你的外壳和对准 |
| 精度（我们实测） | ±2 mm | ±4 mm | - |
| 波束 | 裸板 100° × 80°，透镜收窄 | 8° | 8° |
| 输出 | 3.3 V UART，115200 波特 | RS-485 Modbus RTU、4–20 mA、显示屏 | 3.3 V UART，115200 波特 |
| 供电 | 3.3 V，典型 135 mA（请用 1 A 电源） | 22–24 VDC，最大 0.5 W | 3.3 V |
| 安装 | 带螺纹的透镜天线罩 | G1½ 过程螺纹，IP67 | G1½ 透镜螺纹 |

![实物照片，从左到右：20 m 套件、60 m 开发套件、60 m 整机。](img/level-versions-photo.webp)

几米深的桶、罐和集水坑，需要毫米级精度时选 20 m 套件。高料仓和深井选 60 m 版本，窄波束能避开罐壁回波。

## 接线

**20 m 套件和 60 m 开发者套件（UART）。** 先把 USB 转 TTL 模块设为 **3.3 V**，再按下表接线：

| 转接模块 | 雷达板 |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3.3 V（或单独的 3.3 V、1 A 电源） | 3.3 V |

设置：115200 波特，8N1。收不到数据时，检查 TX/RX 是否交叉，以及模块是否在 3.3 V 而不是 5 V。

**60 m 整机（RS-485）。** 用 22–24 VDC（标称 24 VDC）供电。USB 转 RS-485 模块接到信号端子排左边一对（A、B）。默认 9600 波特、8N1、地址 1。没有应答就对调 485+ 和 485−。距离、液位和百分比是 32 位浮点输入寄存器（Modbus 功能码 04），寄存器表见[协议说明](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md)。4–20 mA 输出在单独的一对端子上输出液位。 显示菜单（语言、单位、显示模式）见[显示菜单指南](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md)（英文）。

60 m 整机出厂不灌封，也可以打开外壳，用雷达板的 UART 做完整设置并查看回波曲线。

## 工具和下载

| 工具 | 说明 |
|---|---|
| [液位计工具](/level/) | 桌面版 Chrome 或 Edge 中的浏览器工具，免安装。UART 和 RS-485 Modbus、演示数据、CSV |
| [Windows 应用](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Windows 10/11 上的同样功能，免安装 |
| [用户指南、协议、规格书](https://github.com/Kymopsis/radar-level-sensor-gui) | GitHub 仓库，含文档和 PDF 规格书 |

下一步：[使用液位计工具](level-tool)。

## 安装建议

![透镜的作用：裸板发出的波束很宽（左），加上喇叭和透镜后收窄到约 8°（右），罐壁和爬梯带来的假回波就少得多。](img/beam-wide-vs-narrow-3d.webp)

- 传感器垂直于液面安装，避开进料流和罐壁。
- 尽量让爬梯、搅拌器和焊缝避开波束，剩下的用虚假回波学习处理。
- 先测一次空罐，把回波曲线留作参考。

购买套件或询批量价：[产品页](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
