---
title: 80 GHz 雷達液位計
nav: 液位計指南
group: Level sensor
description: Kymopsis 80 GHz 雷達液位計套件：版本、引數、3.3 V UART 與 RS-485 Modbus RTU 接線，以及免費工具。
---
# 80 GHz 雷達液位計

76–81 GHz FMCW 雷達，非接觸測量到液面或料面的距離：儲罐、料倉、IBC 噸桶、集水坑、井和明渠。雷達板輸出以米為單位的距離、回波曲線和訊號強度；配置工具可以在 Chrome 或 Edge 裡執行，也有 Windows 版。

> 面向工程師的開發套件，不是經過認證的液位變送器。液位韌體是固定的（不可重新燒錄），套件用於封閉儲罐和容器內的液位測量。

## 選哪個版本

| | 20 m 套件 | 60 m 整機 | 60 m 開發者套件 |
|---|---|---|---|
| 包含 | 雷達板、透鏡天線罩、USB 轉 TTL 模組和連線線 | 雷達板裝在大透鏡後面，鋁合金外殼，自帶顯示屏 | 同樣的雷達板和大透鏡，外殼用我們提供的 STL 自己列印 |
| 量程 | 典型 15 m，標準 20 m，加透鏡最遠 30 m | 最遠 60 m | 取決於你的外殼和對準 |
| 精度（我們實測） | ±2 mm | ±4 mm | - |
| 波束 | 裸板 100° × 80°，透鏡收窄 | 8° | 8° |
| 輸出 | 3.3 V UART，115200 鮑率 | RS-485 Modbus RTU、4–20 mA、顯示屏 | 3.3 V UART，115200 鮑率 |
| 供電 | 3.3 V，典型 135 mA（請用 1 A 電源） | 22–24 VDC，最大 0.5 W | 3.3 V |
| 安裝 | 帶螺紋的透鏡天線罩 | G1½ 過程螺紋，IP67 | G1½ 透鏡螺紋 |

![實物照片，由左至右：20 m 套件、60 m 開發套件、60 m 整機。](img/level-versions-photo.webp)

幾米深的桶、罐和集水坑，需要毫米級精度時選 20 m 套件。高料倉和深井選 60 m 版本，窄波束能避開罐壁回波。

## 接線

**20 m 套件和 60 m 開發者套件（UART）。** 先把 USB 轉 TTL 模組設為 **3.3 V**，再按下表接線：

| 轉接模組 | 雷達板 |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3.3 V（或單獨的 3.3 V、1 A 電源） | 3.3 V |

設定：115200 鮑率，8N1。收不到資料時，檢查 TX/RX 是否交叉，以及模組是否在 3.3 V 而不是 5 V。

**60 m 整機（RS-485）。** 用 22–24 VDC（標稱 24 VDC）供電。USB 轉 RS-485 模組接到訊號端子排左邊一對（A、B）。預設 9600 鮑率、8N1、位址 1。沒有應答就對調 485+ 和 485−。距離、液位和百分比是 32 位浮點輸入暫存器（Modbus 功能碼 04），暫存器表見[協定說明](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md)。4–20 mA 輸出在單獨的一對端子上輸出液位。 顯示選單（語言、單位、顯示模式）見[顯示選單指南](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md)（英文）。

60 m 整機出廠不灌封，也可以開啟外殼，用雷達板的 UART 做完整設定並檢視回波曲線。

## 工具和下載

| 工具 | 說明 |
|---|---|
| [液位計工具](/level/) | 桌面版 Chrome 或 Edge 中的瀏覽器工具，免安裝。UART 和 RS-485 Modbus、示範資料、CSV |
| [Windows 應用程式](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Windows 10/11 上的同樣功能，免安裝 |
| [使用者指南、協定、規格書](https://github.com/Kymopsis/radar-level-sensor-gui) | GitHub 儲存庫，含文件和 PDF 規格書 |

下一步：[使用液位計工具](level-tool)。

## 安裝建議

![透鏡的作用：裸板發出的波束很寬（左），加上喇叭和透鏡後收窄到約 8°（右），罐壁和爬梯帶來的假回波就少得多。](img/beam-wide-vs-narrow-3d.webp)

- 感測器垂直於液面安裝，避開進料流和罐壁。
- 儘量讓爬梯、攪拌器和焊縫避開波束，剩下的用虛假回波學習處理。
- 先測一次空罐，把回波曲線留作參考。

購買套件或詢問大量價格：[產品頁](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
