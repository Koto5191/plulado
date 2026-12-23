# PLULADO protagonist operation test v2 (2026-12-23)

Technical test only. No story, NPC, events, or quests.
Model v14 / material-fixed GLB unchanged. v1 folder is protected.

## Changes from v1 (per El review)
1. Stopping deceleration is now fixed (16 units/s^2) based on current
   speed, not on whether Shift is held.
   Run 4.2 -> stop ~0.26s / ~0.55 units. Walk 2.0 -> ~0.13s.
   (v1 could slide ~1.10 units when releasing WASD+Shift together.)
2. stop / turn animations connected:
   - Releasing input while speed > 1.0 plays "stop" for 0.5s, then idle.
     Small taps below that speed go straight to idle (no forced stop).
   - Input opposite to facing (>70 degrees) while nearly stationary
     plays "turn" in place for 0.45s while rotating, then walking starts.
   - Turning while walking uses smooth facing lerp, not the turn anim.
3. Camera now stays behind the protagonist: offset rotates with a
   smoothed camera yaw that follows facing more slowly than the body.
4. Capsule resized to model height (1.9, center y=0.95).
   Placeholder blocks now have collision bodies.
5. Soft acceleration (14 units/s^2) toward target velocity.

## Automatic test (8 steps)
Walk -> turn while walking -> stop -> idle wait -> walk again ->
run -> stop from run -> turn in place.
Screenshots: walk / turning / stop / walk_again / run /
turn_in_place / end. Result: GLTF err=0, no script errors,
final position (2.15, 0.00, -13.74).

## Known limits
- Walk 2.0 / run 4.2 speeds are still provisional; foot sliding
  against animation stride is not yet measured or tuned.
- stop/turn timing values (0.5s / 0.45s) are first guesses.
- Camera has no collision and no manual orbit yet.

## Controls
WASD move, Shift run. Open as a Godot 4.8 project and run main scene.
