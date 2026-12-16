---
title: レーダーガイドとブラウザツール
nav: 概要
description: Kymopsis レーダー開発キットのガイドとブラウザツール：60 GHz Radar Base と 80 GHz レーダーレベル計。ブラウザで動作、クラウド不要。
---
# レーダーガイドとブラウザツール

Kymopsis レーダー開発キットのセットアップガイドとブラウザツールです：**80 GHz レーダーレベル計**と **60 GHz 在室検知・ジェスチャーレーダー**（在室検知、ハンドジェスチャー、呼吸）。すべてブラウザか自分のネットワーク内で動きます。

## ブラウザツール

[[cards]]
- **レベル計ツール** | 80 GHz レベル計の距離、エコー波形、設定を UART または RS-485 Modbus で読み取ります。 | /level/
- **Radar Base Web アプリ** | 60 GHz Radar Base を USB で接続し、オープンファームウェアをワンクリックで書き込み、結果をリアルタイムで表示します。 | /app/
[[/cards]]

> どちらのツールも Web Serial を使います：デスクトップの Chrome または Edge が必要です。スマホではこのガイドを読むか、Wi-Fi 経由で Radar Base ボードを開いてください。

## 80 GHz レーダーレベル計

76–81 GHz の FMCW レーダーで、タンク、サイロ、ピット、井戸の液体や粉体のレベルを非接触で測ります。不感帯は 6 cm。レベル計ファームウェアは固定で、キットは密閉されたタンクや容器内でのレベル測定用です。

![80 GHz レベル計キットの 3D 図：左は 60 m 版（ホーンと PTFE レンズ付きボード）、右は 20 m 版（レンズレドーム付きボード）。分解時と組立後。](img/level-kits-3d.webp)

- **20 m キット**：レーダーボード + レンズレドーム、当社実測 ±2 mm、3.3 V UART（USB-TTL 変換器付き）。
- **60 m 完成品**：ディスプレイ付きアルミ合金ハウジングに大型レンズ、±4 mm、RS-485 Modbus RTU と 4–20 mA。
- **60 m 開発者キット**：同じボードと大型レンズ。ハウジングは自分で 3D プリント。3.3 V UART。

[[cards]]
- **レベル計ガイド** | どの版を選ぶか、UART と RS-485 の配線、同梱品。 | level-sensor
- **レベル計ツールの使い方** | 接続、レンジ設定、偽エコー学習、Modbus 読み取り、CSV 出力。 | level-tool
[[/cards]]

## 60 GHz 在室検知・ジェスチャーレーダー (Radar Base)

60 GHz レーダーで人の有無、手のジェスチャー、呼吸を検知し、結果をパソコン、スマホ、Home Assistant で見られます。Radar Base は、それを実現するキット内の ESP32-S3 ボードです。

Radar Base は、60 GHz ミリ波レーダーモジュールを、あなたのパソコン、スマホ、スマートホームにつなぎます。
レーダーの処理はレーダー自身のチップが行います。Radar Base はレーダーアプリを読み込み、結果をシンプルな JSON 形式に変換して、
USB と Wi-Fi で提供します。

![60 GHz レーダーモジュールの 3D 図（同縮尺）：左は Radar Base で使う PCB アンテナ基板、右はアンテナ・イン・パッケージ（AiP）モジュール。](img/radar-boards-3d.webp)

[[cards]]
- **はじめに** | 開封から約 15 分でリアルタイム結果：在室検知、ハンドジェスチャー、呼吸（実験的機能、医療用ではありません）。 | getting-started
- **USB でブラウザから使う** | つないで Chrome か Edge で Web アプリを開くだけ。Wi-Fi 不要。 | usb
- **自宅の Wi-Fi につなぐ** | 家のスマホやパソコンから http://kymradar.local で開けます。 | wifi
- **Home Assistant と ESPHome** | MQTT 自動検出、または ESPHome コンポーネント。 | home-assistant
- **独自の連携を作る** | USB または WebSocket 経由で、どのプログラムからも JSON で結果を読めます。 | json-api
- **ダウンロード** | Windows 版 Radar Studio、オープンファームウェア、ソースコード。 | downloads
[[/cards]]

### 全体の構成

[[diagram]]

| 部品 | 役割 |
|---|---|
| レーダーモジュール | レーダーアプリを実行します。各アプリは信号処理の全工程をレーダー上で行い、結果を報告します |
| Radar Base (ESP32-S3) | レーダーアプリを読み込み、結果を JSON に変換し、生データを流し、Web アプリを提供し、Wi-Fi に参加します |
| Web アプリ | タスクを選び、リアルタイムの結果を見て、設定を変えます。Wi-Fi でも USB でも同じアプリで、11 言語に対応します |
| 自分のコード | USB または WebSocket 経由で JSON の結果を読み取ります |
| スマートホーム | MQTT 経由の Home Assistant（自動検出）、ESPHome コンポーネント |

### 動作確認済みのハードウェア

| ハードウェア | 状態 |
|---|---|
| Kymopsis Radar Base 開発キット | 動作確認済み。すぐに使えます。ボードプロファイル付き |
| Kymopsis DIY 構成：ESP32-S3 DevKit とキャリアボード上の 60 GHz レーダーモジュール。[はじめに](getting-started)の配線どおり | 動作確認済み。すぐに使えます。ボードプロファイル付き |
| その他のボードとレーダーモジュール | 未確認。ピン割り当てとボードプロファイルをご自身で確認してください。その場合、アプリには「不明なボード、角度は未校正」と表示されます |

### オープン版と開発キット版

| 機能 | オープンファームウェア | 開発キット用ファームウェア |
|---|---|---|
| レーダーのメモリからレーダーアプリを実行、ライブ表示 | はい | はい |
| USB と Wi-Fi 経由の JSON、11 言語の Web アプリ | はい | はい |
| 家庭の Wi-Fi、ホットスポットへのフォールバック、Home Assistant（MQTT） | はい | はい |
| 生データのストリーム、設定、セルフテスト | はい | はい |
| アプリをレーダー自身のフラッシュに書き込み（バックアップ付き） | - | はい |
| 一括書き込み：PASS / FAIL、カウンター、CSV ログ | - | はい |
| 工場出荷時にボードプロファイルを設定 | - | はい |

## ハードウェアの入手

| キット | 入手先 |
|---|---|
| 80 GHz レーダーレベル計キット | [製品ページ](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| 60 GHz Radar Base 開発キット | [製品ページ](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| 量産、書き込み済みモジュール、カスタムファームウェア | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

どのツールもクラウドアカウントは不要です。レーダーデータは自分のデバイスにだけ残ります。
