# Neon Breaker v2 — 30 levels

Load **Neon Breaker v2.sb3** through Scratch's File → Load from your computer, then click the green flag. This overwrites the previous v2 artifact; v1 remains intact.

## Difficulty

| Level | Speed | Paddle width | Rows | Brick health |
| --- | ---: | ---: | ---: | --- |
| 1 | 22 | 110 | 6 | 1 |
| 10 | 24.7 | 99.2 | 7 | Mixed 1–2 |
| 16 | 26.5 | 92 | 7 | 2 |
| 20 | 27.7 | 87.2 | 8 | Mixed 2–3 |
| 30 | 30.7 | 75.2 | 9 | Mostly 3, some 2 |

- Speed: `22 + 0.3 × (Level − 1)`.
- Paddle width: `110 − 1.2 × (Level − 1)`.
- Rows: `6 + floor((Level − 1) / 8)`; 10 columns, 60–90 bricks.
- Base armor: `1 + floor((Level − 1) / 15)`.
- Extra armor: a brick gains one hit when `((Row × 10 + Column) mod 15) < ((Level − 1) mod 15)`. This spreads tougher bricks through the field gradually each level. Health stays between 1 and 3 throughout the campaign, matching the pip costumes.

Speed uses the existing game's movement units; it is not frames per second. The ball keeps its two movement substeps. At the maximum speed, its vertical movement per substep is 15.35, below the 25px paddle collision band and the 30px expanded brick collision height.

Start with 3 lives. Each cleared nonfinal level awards 100 points and one life, capped at 5. Level 30 ends in victory. Every brick hit earns 10 points; destruction adds 25.

## Layout

44×18 cyan, yellow, and pink bricks with 2px gaps. Column pitch is 46, row pitch is 20, and the first brick center is (-207,94). The open top lane stays clear. At level 30 the lowest row center is -66, leaving room above the paddle. Color is independent of health; white pips show remaining hits.

## Source and validation

`progression_30.py` applies campaign settings to the saved v2 while preserving its layout. For a full rebuild from the original local project, `update_v2.py` creates the artwork and calls `refine_v2.py` and `progression_30.py`. Browser-only edits are not included in local rebuilds.

Run `cd validation && node test-v2.cjs`. Passed: exact settings and health distribution at all 30 levels, costume selection, high-speed paddle and brick bounces at every level's configured speed, scoring, lives, final victory, restart, and game over. Checks run the actual Scratch VM headlessly with deterministic ball positioning; they are not human playtesting or a website rendering test.
