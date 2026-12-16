---
title: 雷达指南与浏览器工具
nav: 概览
description: Kymopsis 雷达开发套件的指南和浏览器工具：60 GHz Radar Base 与 80 GHz 雷达液位计。在浏览器里运行，不用云端。
---
# 雷达指南与浏览器工具

Kymopsis 雷达开发套件的上手指南和浏览器工具：**80 GHz 雷达液位计**和 **60 GHz 人体存在与手势雷达**（人体存在、手势、呼吸）。一切都在你的浏览器或你自己的网络里运行。

## 浏览器工具

[[cards]]
- **液位计工具** | 通过 UART 或 RS-485 Modbus 读取 80 GHz 液位计的距离、回波曲线和设置。 | /level/
- **Radar Base 网页应用** | 通过 USB 连接 60 GHz Radar Base，一键安装开源固件，查看实时结果。 | /app/
[[/cards]]

> 两个工具都用 Web Serial：需要桌面版 Chrome 或 Edge。手机上可以阅读这些指南，或通过 Wi-Fi 打开 Radar Base 开发板。

## 80 GHz 雷达液位计

76–81 GHz FMCW 雷达，非接触测量储罐、料仓、集水坑和井里的液体或固体料位，盲区 6 cm。液位固件是固定的；套件用于封闭储罐和容器内的液位测量。

![80 GHz 液位计套件 3D 图：左为 60 m 版雷达板加喇叭和 PTFE 透镜，右为 20 m 版雷达板加透镜罩，分别展示拆开和装好的样子。](img/level-kits-3d.webp)

- **20 m 套件**：雷达板 + 透镜天线罩，我们实测 ±2 mm，3.3 V UART（附 USB 转 TTL 模块）。
- **60 m 整机**：大透镜装在带显示屏的铝合金外壳里，±4 mm，RS-485 Modbus RTU 和 4–20 mA。
- **60 m 开发者套件**：同样的雷达板和大透镜，外壳自己 3D 打印。3.3 V UART。

[[cards]]
- **液位计指南** | 选哪个版本、UART 和 RS-485 接线、包装内容。 | level-sensor
- **使用液位计工具** | 连接、设置量程、学习虚假回波、读取 Modbus、导出 CSV。 | level-tool
[[/cards]]

## 60 GHz 人体存在与手势雷达 (Radar Base)

用 60 GHz 雷达感知有没有人、手势和呼吸，结果直接显示在电脑、手机或 Home Assistant 里。Radar Base 是套件里负责这件事的 ESP32-S3 主板。

Radar Base 把 60 GHz 毫米波雷达模块连接到你的电脑、手机和智能家居。
雷达工作由雷达自己的芯片完成；Radar Base 把雷达应用加载进去，把结果转成一种简单的 JSON 格式，并通过 USB 和 Wi-Fi 提供出来。

![60 GHz 雷达模块 3D 图（同一比例）：左为 Radar Base 使用的 PCB 天线板，右为封装天线（AiP）模块。](img/radar-boards-3d.webp)

[[cards]]
- **快速上手** | 大约 15 分钟从开箱到实时结果：人体存在、手势、呼吸（实验性，非医疗用途）。 | getting-started
- **通过 USB 在浏览器中使用** | 插上线，在 Chrome 或 Edge 中打开网页应用即可。无需 Wi-Fi。 | usb
- **接入家庭 Wi-Fi** | 在家里用任何手机或电脑访问 http://kymradar.local。 | wifi
- **Home Assistant 和 ESPHome** | MQTT 自动发现，或使用 ESPHome 组件。 | home-assistant
- **开发自己的集成** | 在任何程序中通过 USB 或 WebSocket 以 JSON 读取结果。 | json-api
- **下载** | Windows 版 Radar Studio、开源固件、源代码。 | downloads
[[/cards]]

### 整体结构

[[diagram]]

| 部分 | 作用 |
|---|---|
| 雷达模块 | 运行雷达应用：每个应用在雷达上完成整条信号处理链并上报结果 |
| Radar Base (ESP32-S3) | 加载雷达应用，把结果转成 JSON，推送原始数据流，提供网页应用，接入你的 Wi-Fi |
| 网页应用 | 选择任务、查看实时结果、修改设置。Wi-Fi 和 USB 下是同一个应用，支持 11 种语言 |
| 你自己的代码 | 通过 USB 或 WebSocket 读取 JSON 结果 |
| 智能家居 | 通过 MQTT 接入 Home Assistant（自动发现），ESPHome 组件 |

### 已测试的硬件

| 硬件 | 状态 |
|---|---|
| Kymopsis Radar Base 开发套件 | 已测试。开箱即用；已含板型配置 |
| Kymopsis DIY 方案：ESP32-S3 开发板与载板上的 60 GHz 雷达模块，按[入门](getting-started)接线 | 已测试。开箱即用；已含板型配置 |
| 其他开发板和雷达模块 | 未测试。请自行核对引脚分配和板型配置；应用随后会显示“未知板型，角度未校准” |

### 开放版与开发套件版

| 功能 | 开放固件 | 开发套件固件 |
|---|---|---|
| 从雷达内存运行雷达应用，实时视图 | 是 | 是 |
| 通过 USB 和 Wi-Fi 输出 JSON，11 种语言的网页应用 | 是 | 是 |
| 家庭 Wi-Fi、热点回退、Home Assistant（MQTT） | 是 | 是 |
| 原始数据流、设置与自检 | 是 | 是 |
| 把应用写入雷达自身的闪存，并带备份 | - | 是 |
| 批量写入：PASS / FAIL、计数器、CSV 日志 | - | 是 |
| 出厂设置板型配置 | - | 是 |

## 雷达计算器

kymopsis.com 上的免费在线计算器，带实时曲线，无需注册（页面为英文）：

| 问题 | 计算器 |
|---|---|
| 一个 FMCW 扫频的距离分辨率和最大量程是多少？ | [FMCW 雷达计算器](https://kymopsis.com/tools/fmcw-radar-calculator/?utm_source=radar-site&utm_medium=docs&utm_campaign=calculators) |
| 雷达能看多远，信噪比是多少？ | [雷达方程计算器](https://kymopsis.com/tools/radar-range-equation-calculator/?utm_source=radar-site&utm_medium=docs&utm_campaign=calculators) |
| 天线阵列的波束宽度和视场是多少？ | [雷达角度分辨率计算器](https://kymopsis.com/tools/radar-angle-resolution-calculator/?utm_source=radar-site&utm_medium=docs&utm_campaign=calculators) |

## 购买硬件

| 套件 | 在哪里 |
|---|---|
| 80 GHz 雷达液位计套件 | [产品页](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| 60 GHz Radar Base 开发套件 | [产品页](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| 批量、预烧录模块或定制固件 | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

这些工具都不需要云账号。你的雷达数据只留在你自己的设备上。
