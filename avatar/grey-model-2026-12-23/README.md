# PLULADO protagonist grey model v1

GPTエル設計説明書に基づく第1段階グレーモデルです。色・毛・模様・細かい顔は未実装です。

## Files
- `protagonist_grey_model.obj` — 編集可能なOBJ（部位ごとにオブジェクト分割）
- `protagonist_grey_model.glb` — Godot取り込み検証用GLB
- `grey-model-views.jpg` — 正面・45度・側面・背面・背面45度・反対側面
- `grey-model-turntable.gif` — 360度回転確認
- `grey-model-structure.jpg` — 構造図

## Method
Pythonでパラメトリック生成。Y軸上、Z軸前。胴体は洋梨形回転体、頭部は頬の膨らみと頭頂の後方への流れを変形した楕円体、腕・脚はカプセル、手・足は丸みのある楕円体です。

## WTF judgment
基本構造確認用としては提出可能ですが、正式採用ではありません。頭頂の風の流れはまだ弱く、頭部が卵形寄りに見えます。胴体の前後厚みと腕脚位置は確認できますが、顔・色彩・毛並み・簡易リグ・基本動作は未確認です。

## Unresolved
- 頭頂の風の流れを帽子状にせず強める方法
- 頭と肩の接続の自然さ
- 簡易リグ、待機・歩行・走行・停止・振り向き
- 顔、色彩、胸の斜め模様、短い毛並み
- 小サイズ確認と最小表示サイズ
