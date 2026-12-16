---
title: 80 GHz レーダーレベル計
nav: レベル計ガイド
group: Level sensor
description: Kymopsis 80 GHz レーダーレベル計キット：バージョン、仕様、3.3 V UART と RS-485 Modbus RTU の配線、無料ツール。
---
# 80 GHz レーダーレベル計

液面や粉体面までの距離を非接触で測る 76–81 GHz の FMCW レーダーです。タンク、サイロ、IBC、ピット、井戸、開水路に使えます。ボードはメートル単位の距離、エコー波形、信号強度を出力し、設定ツールは Chrome や Edge、Windows で動きます。

> エンジニア向けの開発キットで、認証済みのレベル発信器ではありません。レベル計ファームウェアは固定（書き換え不可）で、キットは密閉されたタンクや容器内でのレベル測定用です。

## どのバージョンを選ぶか

| | 20 m キット | 60 m 完成品 | 60 m 開発者キット |
|---|---|---|---|
| 内容 | レーダーボード、レンズレドーム、USB-TTL 変換器と配線 | 大型レンズの後ろにボード、アルミ合金ハウジング、ディスプレイ付き | 同じボードと大型レンズ。ハウジングは当社の STL から自分でプリント |
| レンジ | 標準 15 m、通常 20 m、レンズ付きで最大 30 m | 最大 60 m | ハウジングと位置合わせ次第 |
| 精度（当社実測） | ±2 mm | ±4 mm | - |
| ビーム | 裸のボードで 100° × 80°、レンズで絞り込み | 8° | 8° |
| 出力 | 3.3 V UART、115200 baud | RS-485 Modbus RTU、4–20 mA、ディスプレイ | 3.3 V UART、115200 baud |
| 電源 | 3.3 V、標準 135 mA（1 A 電源を使用） | 22–24 VDC、最大 0.5 W | 3.3 V |
| 取り付け | ねじ付きレンズレドーム | G1½ プロセスねじ、IP67 | G1½ レンズねじ |

![実物写真（左から）：20 m キット、60 m 開発キット、60 m 完成品。](img/level-versions-photo.webp)

深さ数メートルのバケツ、タンク、ピットでミリ単位が必要なら 20 m キット。背の高いサイロや井戸には、狭いビームで壁のエコーを避けられる 60 m 版を選んでください。

## 配線

**20 m キットと 60 m 開発者キット（UART）。** USB-TTL 変換器を **3.3 V** に設定してから配線します：

| 変換器 | レーダーボード |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3.3 V（または別の 3.3 V、1 A 電源） | 3.3 V |

設定：115200 baud、8N1。データが来ないときは、TX と RX が交差しているか、変換器が 5 V ではなく 3.3 V かを確認してください。

**60 m 完成品（RS-485）。** 22–24 VDC（公称 24 VDC）で給電します。USB-RS-485 変換器を信号端子台の左側のペア（A、B）につなぎます。既定値：9600 baud、8N1、アドレス 1。応答がなければ 485+ と 485− を入れ替えます。距離、レベル、充填率は 32 ビット浮動小数点の入力レジスタ（Modbus ファンクション 04）で、レジスタ表は[プロトコル資料](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md)にあります。4–20 mA 出力は専用の端子ペアでレベルを出力します。 表示メニュー（言語、単位、表示モード）は[表示メニューガイド](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md)（英語）をご覧ください。

60 m 完成品はポッティングなしで出荷されるので、ハウジングを開けてボードの UART から全設定とエコー波形も使えます。

## ツールとダウンロード

| ツール | 内容 |
|---|---|
| [レベル計ツール](/level/) | デスクトップの Chrome / Edge 用ブラウザツール、インストール不要。UART と RS-485 Modbus、デモデータ、CSV |
| [Windows アプリ](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | Windows 10/11 で同じ機能、インストール不要 |
| [ユーザーガイド、プロトコル、データシート](https://github.com/Kymopsis/radar-level-sensor-gui) | ドキュメントと PDF データシートのある GitHub リポジトリ |

次へ：[レベル計ツールの使い方](level-tool)

## 取り付けのコツ

![レンズの役割：基板だけではビームが広く（左）、ホーンとレンズで約 8° まで絞ると（右）、タンク壁やはしごからの偽エコーが減ります。](img/beam-wide-vs-narrow-3d.webp)

- センサーは液面に垂直に、投入口の流れやタンク壁から離して取り付けます。
- はしご、攪拌機、溶接線はできるだけビームから外し、残りは偽エコー学習で処理します。
- まず空のタンクを測り、エコー波形を基準として残しておきます。

キットの購入や量産の相談：[製品ページ](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
