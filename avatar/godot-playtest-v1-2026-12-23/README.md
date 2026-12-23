# PLULADO protagonist operation test v1 (2026-12-23)

Technical test only. No story, NPC, events, or quests.

- Model: shoulder-finish v14 shape baseline, material-fixed GLB for Godot.
  Original v14 is protected and unchanged.
- Engine: Godot 4.8 stable, Compatibility renderer.
- Controls: WASD move, Shift run. Camera follows from behind-above.

## Checks (El's five points)
1. Walk: moves in input direction, walk animation plays.
2. Stop: releasing input stops without sliding, returns to idle.
3. Turn: facing turns smoothly (lerp, not instant).
4. Turn while walking: movement direction and body facing stay aligned.
5. Walk again: idle to walk transition blends (0.25s crossfade).

## Automatic verification
Ran headless with scripted input: walk forward 2s, turn right while
walking, stop, then run back toward camera.
Result: GLTF err=0, animations idle/run/stop/turn/walk present,
final position (-1.34, 0.00, 2.06), no errors.
Screenshots: playtest_walk.png, playtest_end.png.

## How to run
Open this folder as a Godot 4.8 project and run the main scene,
or unzip plulado-playtest-v1.zip and open it the same way.

## Known limits
- Walk speed 2.0, run speed 4.2 are provisional; foot sliding not yet tuned.
- Stop/turn animations exist in the model but are not yet wired into
  the controller; stopping currently blends walk -> idle.
- Ground and blocks are placeholder shapes for judging movement only.
