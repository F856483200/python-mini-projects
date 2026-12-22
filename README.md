# python-mini-projects

**English** | [简体中文](./README.zh-CN.md)

A collection of standalone Python games and creative drawings. Play Snake or decorate a rotating Christmas tree with your own photos.

Personal blog: [ltomato.com](https://ltomato.com/)

## Projects

| [Snake](#run-snake) | [Christmas Tree](#run-christmas-tree) |
| :---: | :---: |
| ![Snake turning and collecting food](assets/snake.gif) | ![Christmas tree rotating, scattering and regrouping](assets/christmas-tree.gif) |

| Project | Source | What you can learn |
| --- | --- | --- |
| 🐍 Snake | [snake.py](./snake.py) | Draw a grid in Tkinter, handle keyboard input, schedule movement, and detect collisions |
| 🎄 Christmas Tree | [christmas_tree.py](./christmas_tree.py) | Animate 48,000 particles with NumPy and Pygame CE, add bloom, and display floating photos |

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
