---
title: ダウンロード
nav: ダウンロード
group: Develop
---
# ダウンロード

## ファームウェア

いちばん簡単なのは、[Web アプリ](app)の **ファームウェアをインストール** ボタンです（デスクトップ版の Chrome または Edge、ボードは USB 接続）。同じファイルは GitHub にもあります：[Radar Base のリリース](https://github.com/Kymopsis/radar-base/releases)。
ファームウェア 0.9.2 以降にはレーダーアプリ（3D 在室、呼吸と心拍）が含まれます。

## Windows 版 Radar Studio

[Windows 版 Radar Studio 0.9.1 をダウンロード](https://github.com/Kymopsis/radar-base/releases/download/v0.9.1/KymopsisRadarStudio-0.9.1.exe)
（64 ビット、約 60 MB、インストール不要。SHA-256 は
[リリース](https://github.com/Kymopsis/radar-base/releases/tag/v0.9.1)に掲載）。

| 対応 | 機能 |
|---|---|
| すべての Radar Base | USB で接続、シナリオ表示、よく使う設定、スマートホーム（MQTT）設定 |
| Kymopsis Radar Base 開発キット | さらに生データ、レンジ-ドップラー、波形とフィルターの設定、独自のアルゴリズム、バイタルサイン / HRV |

### 「Windows によって PC が保護されました」

Radar Studio はまだコード署名されていないため、初回は Windows SmartScreen に止められることがあります。**詳細情報**を選び、**実行**を選んでください。元のファイルかどうか確かめたいときは、ファイルの SHA-256 をリリースページと照合してください。

## ソースコード

オープンファームウェア、Web アプリ、ESPHome コンポーネント、Arduino ライブラリ：[github.com/Kymopsis/radar-base](https://github.com/Kymopsis/radar-base)。

大量購入、書き込み済みモジュール、カスタムファームウェア： [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base)
