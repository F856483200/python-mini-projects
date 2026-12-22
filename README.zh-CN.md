# python-mini-projects

[English](./README.md) | **简体中文**

这里收集可以独立运行的 Python 小游戏和创意绘图。你可以玩一局贪吃蛇，也可以用自己的照片装饰一棵旋转的圣诞树。

个人博客：[ltomato.com](https://ltomato.com/)

## 项目目录

| [贪吃蛇](#运行贪吃蛇) | [圣诞树](#运行圣诞树) |
| :---: | :---: |
| ![贪吃蛇转向、进食和加分](assets/snake.gif) | ![圣诞树旋转、散开和聚拢](assets/christmas-tree.gif) |

| 项目 | 源码 | 可以学到什么 |
| --- | --- | --- |
| 🐍 贪吃蛇 | [snake.py](./snake.py) | 用 Tkinter 画网格、响应键盘输入、定时移动蛇身并检测碰撞 |
| 🎄 圣诞树 | [christmas_tree.py](./christmas_tree.py) | 用 NumPy 和 Pygame CE 驱动 48,000 个粒子，实现光晕和悬浮相框 |

## 运行贪吃蛇

需要带 Tkinter 的 Python 3 和图形桌面环境。项目使用 Python 3.15.3 验证，无需安装第三方包。

```bash
git clone https://github.com/F856483200/python-mini-projects.git
cd python-mini-projects
```

已有源码时，直接在项目目录运行：

| 系统 | 启动命令 |
| --- | --- |
| Windows | `py snake.py` |
| macOS / Linux | `python3 snake.py` |

如果提示找不到 `tkinter`，请安装与当前 Python 版本匹配的 Tk 支持包。Ubuntu / Debian 的系统 Python 可使用 `sudo apt install python3-tk`。

### 玩法与按键

按空格开始。每局初始方向随机，蛇头上的两只眼睛指示前进方向。每吃一个红点，蛇身增长一格，得分增加 10 分，速度逐渐加快。撞墙或撞到自己即结束，填满棋盘即可通关。关闭窗口后最高分清零。

| 按键 | 操作 |
| --- | --- |
| 方向键 / `W A S D` | 转向，不能直接掉头 |
| `Space` | 开始、暂停、继续，或在结束后再玩一局 |
| `R` | 立即重开 |
| `F11` / `Esc` | 切换全屏 / 退出全屏 |

窗口模式开局为 **30 × 20** 格，进入全屏后扩展到 **40 × 26** 格。退出全屏会保留本局的棋盘大小，以免裁掉蛇身或食物。在窗口模式下重开即可恢复小棋盘。

## 运行圣诞树

**Windows（CMD 或 PowerShell）：** 如果项目目录中还没有 `.venv`，先运行 `py -m venv .venv` 创建虚拟环境。然后在项目目录运行：

```bat
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe christmas_tree.py
```

**macOS / Linux：** 在项目目录激活 Python 3 虚拟环境后运行：

```bash
python -m pip install -r requirements.txt
python christmas_tree.py
```

按 **空格** 让粒子散开或聚拢，按 **← / →** 旋转，按 **F11** 切换全屏。**Esc** 退出全屏，在窗口模式下关闭程序。

将 JPG、PNG 或 WebP 照片放入 `photos/` 后重启程序。默认按文件名顺序最多展示 8 张，居中裁成正方形。为避免将个人照片放入仓库，可在启动时加上 `--photos "相册路径" --count 12`，指定仓库外的相册目录和展示数量上限。
