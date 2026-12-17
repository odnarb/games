# Scratch Classics • Arcade Edition

2026-12-16 | GPT-6.3 Astra | Pro | Fast mode off

Open the **build** folder for ten playable, editable Scratch 3 projects. Each file contains its artwork, game logic, and sound effects. The **base** folder holds the original input projects from the corrected ten-game pack. This edition is independent of any later changes in Scratch My Stuff.

## Play

1. Open a fresh project in the [Scratch editor](https://scratch.mit.edu/projects/editor/) or the Scratch desktop app. Save anything you have open first.
2. Choose **File → Load from your computer** and select one of the **build** files below.
3. Click the **green flag**. Start with **Space**, the **Play** button, or a click on the illustration. The green flag always returns to the title screen.

| Game | Goal | Controls |
| --- | --- | --- |
| [01 Maze Runner](build/01-Maze-Runner.sb3) | Find the portal in three mazes. Try to match 105 moves across all three. | Use the arrow keys. |
| [02 Snek](build/02-Snek.sb3) | Eat 16 apples as the snake speeds up. | Steer with the arrow keys. |
| [03 Minesweeper](build/03-Minesweeper.sb3) | Reveal 30 safe tiles. Each opening has 12 possible boards and a safe first reveal. | Click to reveal. Hover and press F to toggle a flag. |
| [04 Stack Shift](build/04-Stack-Shift.sb3) | Complete rows. Watch the next piece to plan a landing. | Left and right move, up rotates, down drops faster. |
| [05 Star Swarm](build/05-Star-Swarm.sb3) | Clear all 20 invaders with three lives. | Move left and right. Hold Space to fire. Release Space before starting another round. |
| [06 Neon Rally](build/06-Neon-Rally.sb3) | Two players race to seven points. Paddle contact changes the return angle. | Left player uses W and S. Right player uses up and down. |
| [07 Drift Field](build/07-Drift-Field.sb3) | Clear rocks while managing momentum and three lives. | Left and right turn, up adds thrust, F fires. Use the green flag to restart. |
| [08 Lunar Lander](build/08-Lunar-Lander.sb3) | Center the craft over the lights with speed below 2.6. Unused fuel earns points. | Left and right steer. Hold up for thrust. Each successful landing switches the approach side. |
| [09 Road Hopper](build/09-Road-Hopper.sb3) | Make five crossings through six lanes. | Tap the arrow keys to hop. |
| [10 Sky Shield](build/10-Sky-Shield.sb3) | Protect six cities and reach 600 points. | Aim with the mouse. Click or press F to create a pulse. |

## Preview

Each pair shows the title screen and a simulated round rendered from the assets in the Scratch project. The **Cover illustration** sprite holds a JPEG from **artwork**. The game scenes use editable vector costumes and backdrops.

![Ten title screens and ten gameplay scenes](Arcade-Preview.png)

## Development

From this directory, run the following with Python 3.12. The build and regression checks use the standard library. Building overwrites the matching files in **build**. Keep any direct Scratch edits separately or incorporate them into the generators before rebuilding.

```sh
python tools/build.py
python tools/check.py
python tools/smoke.py build --extended
python tools/test_puzzles.py
```

For one game, pass its number to the builder, for example `python tools/build.py 8`. The paired game modules modify the originals in memory. The shared modules provide the title screen layout, score digits, synthesized audio and Scratch blocks. The builder leaves **base** unchanged.

The lettering cache holds vector outlines for the current captions. To generate new captions beyond the cache, install fontTools and point `ARCADE_FONT_DIR` to a directory containing `barlow-condensed/BarlowCondensed_700Bold_Italic.ttf` and `space-grotesk/SpaceGrotesk_700Bold.ttf`.

To refresh the optional preview after the simulation, run `node tools/render.cjs` with Sharp available to Node.js and the unzip command on your path. Copy `tools/render/preview.png` to `Arcade-Preview.png`.

## Verification

The package checks cover asset hashes, SVG parsing, WAV lengths, block references, variable links, and stage structure. The deterministic simulator reads the packaged blocks, exercises controls and scores, and follows each game through a round and restart or a new landing approach. Puzzle tests cover all 36 opening positions, flags, losses, wins, rotation, line clearing, and restarts.

This simulator approximates timing and uses rectangular collision checks. It cannot verify Scratch’s pixel-level collisions, visual effects, audio playback, or browser performance. For a manual check, load each build in Scratch, play a round with sound on, verify the score and end screen, and try restarting. Pay particular attention to the busy board in Stack Shift and the moving edges of vehicles in Road Hopper.
