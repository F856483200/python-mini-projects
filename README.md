# python-mini-projects

**English** | [简体中文](./README.zh-CN.md)

A collection of standalone Python games and creative drawings. The first project is Snake, implemented in a single file. Future ideas include a falling-block puzzle game, a Christmas tree drawing, and an animated heart.

Personal blog: [ltomato.com](https://ltomato.com/)

## Projects

| Project | Source | What you can learn |
| --- | --- | --- |
| 🐍 Snake | [snake.py](./snake.py) | Draw a grid in Tkinter, handle keyboard input, schedule movement, and detect collisions |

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

## Rules and controls

Press Space to start. Each round begins in a random direction. The snake’s eyes show which way it will move. Each red dot adds one segment and 10 points. The snake gradually speeds up. Hitting a wall or your own body ends the round. Fill the board to win. The high score resets when you close the window.

| Key | Action |
| --- | --- |
| Arrow keys / `W A S D` | Turn. Direct reversals are blocked. |
| `Space` | Start, pause, resume, or play again after a round ends |
| `R` | Restart immediately |
| `F11` / `Esc` | Toggle fullscreen / exit fullscreen |

The board starts at **30 × 20** cells in windowed mode and expands to **40 × 26** in fullscreen. Leaving fullscreen keeps the larger board so the snake and food stay in bounds. Restart in windowed mode to return to the smaller board.
