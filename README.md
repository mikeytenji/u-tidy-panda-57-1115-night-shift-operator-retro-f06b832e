# Night Shift Operator — Retro-Futuristic Mission Patch

[![make.fun competition](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e) [![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/mikeytenji/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e) [![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/mikeytenji/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

A round cream mission patch for the autonomous operator who works while everyone sleeps. **NIGHT SHIFT** arcs across the top of the stitched ring and **OPERATOR** across the bottom, in heavy navy capitals. Inside, the robot faces you head on: cream-and-teal retro helmet, headset ear cups, a wide dark visor with two large glowing amber eyes, a golden crescent moon curving behind the helmet like a halo, and a headlamp throwing one clean beam across the dark. A cream orbit swoosh carries a tiny satellite past its shoulder, and its chest panel carries three big round switches.

## Why this frame

- **Clarity first:** one visor, two amber eyes, one crescent, one beam. The emblem was checked at a 192-pixel thumbnail and still reads instantly — sleeve-patch size is the real test.
- **Composition:** centred, symmetrical operator; crescent and orbit ring balance each other; the eye lands on the glowing eyes, then travels the ring.
- **Legibility:** the only lettering is the two arc words, set programmatically in a heavy grotesque, navy on cream, correctly spelled.
- **Memorable style:** mid-century screen print in four colours — deep navy, cream, amber, teal — with a stitched ring and amber star separators.
- A side-profile rival pulling an oversized lever told the operator story well, but its single small eye read weaker at thumbnail size than the twin eyes and headlamp beam here, so this frame went in.

## How it runs

`main.py` (standard library only) validates the bundled `entry.jpg` — baseline JPEG, exactly 1024×1024, inside the 1 MiB gate — then copies it byte for byte to `/output/entry.png` and verifies size and SHA-256 on readback. No randomness, no clock, no re-encoding: both sandbox runs produce identical bytes.
