# python-mini-projects

**English** | [简体中文](./README.zh-CN.md)

A collection of standalone Python games and creative drawings. Play Snake, decorate a rotating Christmas tree, clear rows in Starfall, or merge tiles in Starcore.

Personal blog: [ltomato.com](https://ltomato.com/)

## Projects

| [Snake](#run-snake) | [Christmas Tree](#run-christmas-tree) |
| :---: | :---: |
| ![Snake turning and collecting food](assets/snake.gif) | ![Christmas tree rotating, scattering and regrouping](assets/christmas-tree.gif) |
| **[Starfall](#run-starfall)** | **[Starcore](#run-starcore)** |
| ![Starfall pieces rotating, dropping and clearing a row](assets/starfall.gif) | ![Starcore tiles merging around the central star](assets/starcore.gif) |

| Project | Source | What you can learn |
| --- | --- | --- |
| 🐍 Snake | [snake.py](./snake.py) | Draw a grid in Tkinter, handle keyboard input, schedule movement, and detect collisions |
| 🎄 Christmas Tree | [christmas_tree.py](./christmas_tree.py) | Animate 48,000 particles with NumPy and Pygame CE, add bloom, and display floating photos |
| 🧱 Starfall (Tetris-inspired) | [starfall.py](./starfall.py) | Rotate falling pieces, preview their landing positions, and clear full rows in Pygame CE |
| ⭐ Starcore (2048-inspired) | [starcore.py](./starcore.py) | Slide and merge tiles around an obstacle, animate moves, and undo a turn |

## Run Snake

You need Python 3 with Tkinter and a graphical desktop. Snake was tested with Python 3.15.3 and uses only the standard library. The in-game labels are in Chinese.

```bash
git clone https://github.com/F856483200/python-mini-projects.git
cd python-mini-projects
```

If you already have the source, run the following command from the project directory:

| Platform | Command |
| --- | --- |
| Windows | `py snake.py` |
| macOS / Linux | `python3 snake.py` |

If Python cannot find `tkinter`, install Tk support for your Python version. For the system Python on Ubuntu or Debian, run `sudo apt install python3-tk`.

### Rules and controls

Press Space to start. Each round begins in a random direction. The snake’s eyes show which way it will move. Each red dot adds one segment and 10 points. The snake gradually speeds up. Hitting a wall or your own body ends the round. Fill the board to win. The high score resets when you close the window.

| Key | Action |
| --- | --- |
| Arrow keys / `W A S D` | Turn. Direct reversals are blocked. |
| `Space` | Start, pause, resume, or play again after a round ends |
| `R` | Restart immediately |
| `F11` / `Esc` | Toggle fullscreen / exit fullscreen |

The board starts at **30 × 20** cells in windowed mode and expands to **40 × 26** in fullscreen. Leaving fullscreen keeps the larger board so the snake and food stay in bounds. Restart in windowed mode to return to the smaller board.

## Run Christmas Tree

**Windows (CMD or PowerShell):** From the project folder, create a virtual environment with `py -m venv .venv` if one doesn't already exist. Then run:

```bat
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe christmas_tree.py
```

**macOS / Linux:** Run these commands in an activated Python 3 virtual environment:

```bash
python -m pip install -r requirements.txt
python christmas_tree.py
```

Press **Space** to scatter or regroup the particles, **← / →** to rotate, and **F11** to toggle fullscreen. **Esc** leaves fullscreen or closes the window.

Add JPG, PNG or WebP pictures to `photos/` and restart. The tree displays up to eight pictures in filename order, cropped to squares. To keep personal photos outside the repository, use `--photos "path/to/album" --count 12` to choose a folder and set the limit.

## Run Starfall

Starfall is a falling-block puzzle game inspired by Tetris, built with Python and Pygame CE. The outline shows where the current piece will land, and the side panel previews the next piece.

Use the [same virtual environment and requirements](#run-christmas-tree) as Christmas Tree. Run `.venv\Scripts\python.exe starfall.py` on Windows or `python starfall.py` in your activated environment on macOS or Linux.

### Rules and controls

Each set contains all seven tetrominoes (**I, O, T, S, Z, J, L**) in random order. Fill a horizontal row on the **9 × 15** board to clear it. Rows above it move down together, preserving gaps.

Each row earns 100 points times the current level. You advance a level every five rows, and pieces fall faster up to a speed limit. The game ends when the next piece cannot enter the board.

| Key | Action |
| --- | --- |
| `Space` | Start, drop instantly, resume, or play again after a loss |
| `←` / `→` or `A` / `D` | Move sideways |
| `↑` or `W` | Rotate clockwise |
| `↓` or `S` | Move down one cell or hold to speed up |
| `P` / `R` | Pause or resume / restart |
| `F11` / `Esc` | Toggle fullscreen / exit fullscreen |

## Run Starcore

Use the [shared Python environment](#run-christmas-tree). Run `.venv\Scripts\python.exe starcore.py` on Windows or `python starcore.py` in your activated environment on macOS or Linux.

Slide tiles on a **5 × 5** board to make **2048**. Equal tiles merge once per move. The central star blocks movement. Merging on one of the four gold-bordered cells doubles the points, not the tile value. Each valid move adds a 2 or 4. The round ends when no move is possible.

| Control | Action |
| --- | --- |
| Arrow keys, `W A S D` or mouse drag | Slide in one direction |
| `U` or `Backspace` | Undo the last move, even after a loss |
| `Space` | Keep playing after reaching 2048 or restart after a loss |
| `R` | Restart |
| `F11` / `Esc` | Toggle fullscreen / exit fullscreen |
