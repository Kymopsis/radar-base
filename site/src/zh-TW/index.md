---
title: 雷達指南與瀏覽器工具
nav: 總覽
description: Kymopsis 雷達開發套件的指南與瀏覽器工具：60 GHz Radar Base 與 80 GHz 雷達液位計。在瀏覽器中執行，不需要雲端。
---
# 雷達指南與瀏覽器工具

Kymopsis 雷達開發套件的入門指南與瀏覽器工具：**80 GHz 雷達液位計**與 **60 GHz 人體存在與手勢雷達**（人體存在、手勢、呼吸）。一切都在你的瀏覽器或你自己的網路中執行。

## 瀏覽器工具

[[cards]]
- **液位計工具** | 透過 UART 或 RS-485 Modbus 讀取 80 GHz 液位計的距離、回波曲線與設定。 | /level/
- **Radar Base 網頁應用程式** | 透過 USB 連接 60 GHz Radar Base，一鍵安裝開源韌體，查看即時結果。 | /app/
[[/cards]]

> 兩個工具都使用 Web Serial：需要桌面版 Chrome 或 Edge。在手機上可以閱讀這些指南，或透過 Wi-Fi 開啟 Radar Base 開發板。

## 80 GHz 雷達液位計

76–81 GHz FMCW 雷達，非接觸量測儲槽、料倉、集水坑與井中的液體或固體料位，盲區 6 cm。液位韌體為固定版本；套件用於密閉儲槽與容器內的液位量測。

![80 GHz 液位計套件 3D 圖：左為 60 m 版雷達板加喇叭和 PTFE 透鏡，右為 20 m 版雷達板加透鏡罩，分別展示拆開和裝好的樣子。](img/level-kits-3d.webp)

- **20 m 套件**：雷達板 + 透鏡天線罩，我們實測 ±2 mm，3.3 V UART（附 USB 轉 TTL 模組）。
- **60 m 整機**：大透鏡裝在附顯示器的鋁合金外殼中，±4 mm，RS-485 Modbus RTU 與 4–20 mA。
- **60 m 開發者套件**：相同的雷達板與大透鏡，外殼自行 3D 列印。3.3 V UART。

[[cards]]
- **液位計指南** | 選哪個版本、UART 與 RS-485 接線、包裝內容。 | level-sensor
- **使用液位計工具** | 連線、設定量程、學習假回波、讀取 Modbus、匯出 CSV。 | level-tool
[[/cards]]

## 60 GHz 人體存在與手勢雷達 (Radar Base)

用 60 GHz 雷達感知有沒有人、手勢和呼吸，結果直接顯示在電腦、手機或 Home Assistant 裡。Radar Base 是套件裡負責這件事的 ESP32-S3 主板。

Radar Base 把 60 GHz 毫米波雷達模組連接到你的電腦、手機和智慧家庭。
雷達的運算由雷達自己的晶片完成；Radar Base 把雷達應用載入進去，把結果轉成一種簡單的 JSON 格式，並透過 USB 和 Wi-Fi 提供出來。

![60 GHz 雷達模組 3D 圖（同一比例）：左為 Radar Base 使用的 PCB 天線板，右為封裝天線（AiP）模組。](img/radar-boards-3d.webp)

[[cards]]
- **快速入門** | 約 15 分鐘從開箱到即時結果：人體存在、手勢、呼吸（實驗性，非醫療用途）。 | getting-started
- **透過 USB 在瀏覽器中使用** | 插上線，在 Chrome 或 Edge 中開啟網頁應用程式即可。不需要 Wi-Fi。 | usb
- **接入家用 Wi-Fi** | 在家中用任何手機或電腦連到 http://kymradar.local。 | wifi
- **Home Assistant 與 ESPHome** | MQTT 自動探索，或使用 ESPHome 元件。 | home-assistant
- **開發自己的整合** | 在任何程式中透過 USB 或 WebSocket 以 JSON 讀取結果。 | json-api
- **下載** | Windows 版 Radar Studio、開源韌體、原始碼。 | downloads
[[/cards]]

### 整體架構

[[diagram]]

| 部分 | 功能 |
|---|---|
| 雷達模組 | 執行雷達應用：每個應用在雷達上完成整條訊號處理鏈並回報結果 |
| Radar Base (ESP32-S3) | 載入雷達應用，把結果轉成 JSON，串流原始資料，提供網頁應用程式，連上你的 Wi-Fi |
| 網頁應用程式 | 選擇任務、查看即時結果、修改設定。Wi-Fi 和 USB 下是同一個應用程式，支援 11 種語言 |
| 你自己的程式碼 | 透過 USB 或 WebSocket 讀取 JSON 結果 |
| 智慧家庭 | 透過 MQTT 連接 Home Assistant（自動探索），ESPHome 元件 |

### 已測試的硬體

| 硬體 | 狀態 |
|---|---|
| Kymopsis Radar Base 開發套件 | 已測試。開箱即用；已含板型設定檔 |
| Kymopsis DIY 方案：ESP32-S3 開發板與載板上的 60 GHz 雷達模組，依[入門](getting-started)接線 | 已測試。開箱即用；已含板型設定檔 |
| 其他開發板與雷達模組 | 未測試。請自行核對腳位配置與板型設定檔；應用程式隨後會顯示「未知板型，角度未校準」 |

### 開放版與開發套件版

| 功能 | 開放韌體 | 開發套件韌體 |
|---|---|---|
| 從雷達記憶體執行雷達應用，即時檢視 | 是 | 是 |
| 透過 USB 與 Wi-Fi 輸出 JSON，11 種語言的網頁應用 | 是 | 是 |
| 家用 Wi-Fi、熱點備援、Home Assistant（MQTT） | 是 | 是 |
| 原始資料串流、設定與自我測試 | 是 | 是 |
| 把應用寫入雷達本身的快閃記憶體，並附備份 | - | 是 |
| 批次寫入：PASS / FAIL、計數器、CSV 紀錄 | - | 是 |
| 出廠設定板型設定檔 | - | 是 |

## 購買硬體

| 套件 | 在哪裡 |
|---|---|
| 80 GHz 雷達液位計套件 | [產品頁](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| 60 GHz Radar Base 開發套件 | [產品頁](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| 大量採購、預燒錄模組或客製韌體 | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

這些工具都不需要雲端帳號。你的雷達資料只留在你自己的裝置上。
