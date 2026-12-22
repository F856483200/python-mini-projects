# python-mini-projects

[English](./README.md) | **简体中文**

这里收集可以独立运行的 Python 小游戏和创意绘图。第一个项目是贪吃蛇，全部代码都在一个文件里。后续计划加入俄罗斯方块、圣诞树绘图和爱心动画。

个人博客：[ltomato.com](https://ltomato.com/)

## 项目目录

| 项目 | 源码 | 可以学到什么 |
| --- | --- | --- |
| 🐍 贪吃蛇 | [snake.py](./snake.py) | 用 Tkinter 画网格、响应键盘输入、定时移动蛇身并检测碰撞 |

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

## 玩法与按键

按空格开始。每局初始方向随机，蛇头上的两只眼睛指示前进方向。每吃一个红点，蛇身增长一格，得分增加 10 分，速度逐渐加快。撞墙或撞到自己即结束，填满棋盘即可通关。关闭窗口后最高分清零。

| 按键 | 操作 |
| --- | --- |
| 方向键 / `W A S D` | 转向，不能直接掉头 |
| `Space` | 开始、暂停、继续，或在结束后再玩一局 |
| `R` | 立即重开 |
| `F11` / `Esc` | 切换全屏 / 退出全屏 |

窗口模式开局为 **30 × 20** 格，进入全屏后扩展到 **40 × 26** 格。退出全屏会保留本局的棋盘大小，以免裁掉蛇身或食物。在窗口模式下重开即可恢复小棋盘。
