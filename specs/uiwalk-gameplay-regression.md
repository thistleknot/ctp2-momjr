# UIWalk Gameplay Regression

## Purpose

Verify the game accepts the ordered player actions through UIWalk at 800×600.
The test drives the real executable and verifies game state from engine logs
and saved screenshots.

## Current disposition

Use the second starting Peasant for movement: the engine log shows two
player-owned Peasants, while the previous nine-turn wait produced no new unit.

## Ordered runtime cases

1. **Main menu:** launch the game, randomly sample two safe main-menu buttons,
   invoke their real callbacks, and capture each resulting screen.
2. **Load MoM:** open scenario selection, choose the MoM pack by its live
   directory-derived row, load its first scenario, start, and capture gameplay.
3. **Found and queue:** press the MoM settler action, confirm the city/build
   screen appears, select the first available unit, add it to the queue, and
   capture the updated screen.
4. **Move unit:** close the build screen, select the remaining starting
   Peasant with `o`, move one tile with keypad 6, and capture its position.
5. **Auto-Explore:** issue the `i` command to that same army and verify the
   engine accepts an `ORDER_AUTO_EXPLORE` order at its new position.

The test launches the actual debug executable once and drives its real UI and
game state; it does not mock input dispatch. Each case runs in the same process
and ordered state. The runner asserts engine-log state changes and preserves
screenshots at each checkpoint, the executable path, client geometry, and exit.

## Acceptance

- **R1:** When the test starts, the system shall verify the isolated profile
  is windowed at 800×600.
- **R2:** When the game launches, the system shall verify the feature binary
  path and `ORDER_AUTO_EXPLORE` marker.
- **R3:** When the menu test runs, the system shall process two sampled button
  callbacks.
- **R4:** When a sampled button callback completes, the system shall capture
  its resulting screen.
- **R5:** When the MoM scene loads, the system shall record its scenario data
  path in the engine log.
- **R6:** When the starting Peasant settles, the system shall record city
  creation in the engine log.
- **R7:** When the player queues Spearmen, the system shall record the queued
  unit in the engine log.
- **R8:** When the MoM scenario initializes, the system shall create two
  starting Peasants for the player.
- **R9:** When keypad 6 is sent to the surviving Peasant, the system shall
  record an `ORDER_MOVE_TO` entry for that army.
- **R10:** When `i` is sent to that army after it moves, the system shall
  record `ORDER_AUTO_EXPLORE` for the same army at a different position.
- **R11:** When the journey ends, the system shall close the game process.
- **R12:** When the game process closes, the system shall restore the runtime
  overlay and preserve screenshots and logs.

## Run

From `Scenarios/mom`, use the documented UIWalk launcher with
`UIWALK_INSTALL_ROOT` set to an isolated 800×600 install,
`UIWALK_SOURCE_ROOT` set to the feature build, `UIWALK_LAUNCHER=1`, and
`--save none --marker ORDER_AUTO_EXPLORE --use-debug-exe`.
