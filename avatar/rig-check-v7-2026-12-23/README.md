# PLULADO protagonist rig check v7

簡易リグ短期工程の最終確認資料です。正式リグ採用ではありません。

## Coordinate definition
- `root_world_z`: キャラクター本体のワールド座標Z。
- `left_sole_contact_world_z` / `right_sole_contact_world_z`: 足裏接触点のワールド座標Z。足の原点ではない。
- 接地区間では足裏接触点のワールド座標Zを固定し、遊脚区間でのみ前方へ移動させる。

## Files
- `walk-foot-contact-world.csv`, `run-foot-contact-world.csv`, `neck-enlarged-sheet.jpg`

Godot実機確認、正式スケルトン、スキニングは未実施。
