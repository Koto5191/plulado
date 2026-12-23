# PLULADO protagonist operation test v3 (2026-12-23)

Technical test only. No story, NPC, events, or quests.
Model v14 / material-fixed GLB unchanged. v1 and v2 folders protected.

## Changes from v2 (per El review)
1. stop / turn timing synced to animation length:
   - stop animation is 2.64s in the GLB; played at 4.4x speed so it
     completes in 0.6s, and the timer starts only on state entry
     (v2 reset the timer every frame while speed > 1.0).
   - turn animation is 2.16s; played at 3.6x speed, completes in 0.6s.
   - Blend time reduced 0.25s -> 0.15s.
2. WASD is now camera-relative: W = screen forward, S = back,
   A/D = screen left/right, based on smoothed camera yaw.
3. Screenshot timing fixed: stop shot 0.15s after stop starts,
   turn shot during the turn, not after returning to walk/idle.
4. Project name corrected to v3.

## Automatic test
Same 8 steps as v2. Because movement is now camera-relative, the
path differs from v2; final position (-3.04, 0.00, 0.89).
GLTF err=0, no script errors.

## Known limits
- Foot sliding / stride vs speed still not measured. Walk 2.0 and
  run 4.2 remain provisional.
- Block collision bodies exist but an automated collision check
  (walking into a block) has not been run yet.
- Camera collision avoidance and manual orbit not implemented.
- Test lighting is bright; white parts can blow out. Low priority.

## Controls
WASD move (camera-relative), Shift run.
Open as a Godot 4.8 project and run main scene.
