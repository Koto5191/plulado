# PLULADO protagonist v14 Godot check

Godot 4.8 stable（公式Linux x86_64、SHA512照合済み）で、肩仕上げv14 GLBを実際に読み込んで確認した記録です。
v14本体（コミット236e2c8）は変更していません。v15は作っていません。

## 確認できたこと

- GLB読み込み成功（GLTFDocument.append_from_file err=0）。
- Skeleton3D 13ボーン（root / hips / spine / neck / head / arm_L / hand_L / arm_R / hand_R / leg_L / foot_L / leg_R / foot_R）。
- AnimationPlayerに idle / walk / run / stop / turn の5アニメーションがあり、再生・シークできた。
- 静止姿勢の正面・側面・背面、両腕横上げ65度、両腕前上げ65度、片腕だけの横上げ・前上げ、walk / run / turn、脇の拡大を確認した（godot-v14-check-sheet.jpg）。
- 腕上げで脇の膜状の伸びや肩の破れは見られなかった。
- 脇の拡大では細い影と小さな段差が残るが、表示破綻ではない。

## 見つかった問題：マテリアルの金属度

- v14 GLBのマテリアルは metallicFactor を省略している。glTFの既定値は1.0のため、Godotでは金属として扱われ、側面・背面が真っ黒に表示された。
- 形状・ウェイト・アニメーションの問題ではない。
- metallicFactor=0.0 を明記しただけの修正版GLBをローカルで作成し、バイナリ部分（形状・ウェイト・アニメーション）がv14と完全一致すること、Godotで上書きなしに明るく表示されることを確認した。
- 修正版を正式版として置くかどうかは、こときさんとエルさんの判断待ちである。v14本体は保護したままである。

## 未確認・残課題

- Blender制作元データは未提出のまま。
- 左脇y≈0.81の細長い三角形2個は残課題のまま。単純なエッジフリップは行わない。
- 正式モデル採用は、こときさんの最終判断待ちである。
