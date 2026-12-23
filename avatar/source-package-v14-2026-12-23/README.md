# PLULADO protagonist v14 production source package

これはBlenderの .blend ファイルではありません。
v14はBlenderではなく、Pythonスクリプトによる再構築で制作されたため、制作元データとして
再現に必要なスクリプト一式と手順を保管するものです。正式モデル採用ではありません。

## 収録内容

- make_grey_v9.py / make_rig_v1.py / make_rig_v2.py: 土台モデルとリグの生成
- v10の生成スクリプトは残っておらず、v10 GLB自体が入力として必要である
- shoulder-union-v12/build_v12.py ほか: v12（肩と胴体のブーリアン一体化）
- shoulder-socket-v13/build_v13.py, local_cleanup.py ほか: v13（肩ソケット分離）
- shoulder-finish-v14/build_v14.py, local_cleanup.py ほか: v14（段階的な隙間・腕内側の丸み・法線再計算）
- godot-check/check.gd: Godot 4.8での確認スクリプト

## 再現手順の概要

1. 土台GLB（v10の入力）から build_v12.py で肩を一体化する。
2. build_v13.py で脇を分離し肩ソケットだけを接続する。
3. build_v14.py で y=0.88〜0.96 の段階的な隙間と腕内側の膨らみを適用する。
4. マテリアルは metallicFactor=0.0 を明記する（派生GLB 2975ea4）。

## 注意

- .blend 形式の制作元データは存在しない。Blenderで編集する場合は、v14 GLBをインポートして
  新たに .blend として保存する必要がある。その場合は形状・ウェイト・アニメーションが
  保持されるか再確認すること。
- 左脇y≈0.81の細長い三角形2個と、脇の細い影・小さな段差は残課題である。
