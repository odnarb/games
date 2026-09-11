# Neon Breaker

A complete, editable Scratch 3 brick-breaker game. The current **v2 has 30 levels**, starting at speed 22.

Load **Neon Breaker v2.sb3** for the latest game. See [V2-NOTES.md](V2-NOTES.md) for current progression, rebuilding, and validation. The original eight-level files and v1 backup are retained.

![Current game preview](preview-v2.png)

The instructions and difficulty table below describe the original eight-level version.

## Load into Scratch

1. Open https://scratch.mit.edu/projects/editor/ and close the tutorial if it appears.
2. Select **File → Load from your computer**.
3. Choose **Neon Breaker.sb3**. This loads all code, sprites, and costumes together.
4. Click the green flag. Move with the mouse or left/right arrow keys; press **Space** to launch.

Loading replaces the project currently in the editor, so save any existing work first.
To restart after winning or losing, click the green flag.

## Included files

- `Neon Breaker.sb3`: complete game; this is the only file needed to play.
- `Neon Breaker Artwork.zip`: separate SVG costumes and backdrop for customization.
- `artwork/`: the same individual SVG assets, importable through Upload Costume / Upload Backdrop.
- `build_game.py`: reproducible project generator; uses only Python's standard library.
- `project.json`: readable source for all native Scratch blocks.
- `validation/test.cjs`: automated tests using the Scratch VM in headless mode.

## Difficulty and rules

| Level | Bricks | Hits per brick | Speed | Paddle width |
| --- | ---: | ---: | ---: | ---: |
| 1 | 21 | 1 | 4.00 | 100 |
| 2 | 28 | 1 | 4.55 | 95 |
| 3 | 28 | 1 | 5.10 | 90 |
| 4 | 35 | 2 | 5.65 | 85 |
| 5 | 35 | 2 | 6.20 | 80 |
| 6 | 42 | 2 | 6.75 | 75 |
| 7 | 42 | 3 | 7.30 | 70 |
| 8 | 49 | 3 | 7.85 | 65 |

Speed is the vertical movement budget per game loop in Scratch coordinates; horizontal movement varies with paddle contact. Actual animation rate depends on the device.

Start with 3 lives. Clearing levels 1–7 grants one life (up to 5) and 100 points. Each hit earns 10 points; breaking a brick earns another 25. Clear level 8 to win. Brick pips and colors show remaining hits. Aiming with the paddle edges changes the ball's angle.

## Design

The Stage owns progression and difficulty. Paddle handles mouse and keyboard movement. Ball owns physics and lives. Brick creates a grid of clones and handles their health. Messages displays launch, victory, and game-over panels. Broadcast-and-wait collision checks and two movement substeps prevent overlapping damage and reduce missed collisions. No extensions, cloud variables, external assets, or network access are needed to play.

## Validation

Run `python3 build_game.py` to regenerate. Run `cd validation && npm ci --ignore-scripts && node test.cjs` for logic checks.

The project was loaded into the Scratch VM and tested for launch, keyboard movement, paddle boundaries, wall and paddle bounces, damage/scoring, life loss, progression through all eight levels, bonus-life limits, victory, restart, and game over. Tests direct the ball into bricks to cover progression deterministically; they are not a human playtest. Headless tests do not render costumes; artwork is checked separately. The project has not been uploaded to or playtested in the Scratch website.
