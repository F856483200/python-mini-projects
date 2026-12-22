import random
import tkinter as tk

DIRS = [(0, -1), (-1, 0), (0, 1), (1, 0)]
KEYS = dict(zip('up left down right w a s d'.split(), DIRS * 2))
MESSAGES = {'ready': '空格开始', 'paused': '已暂停 · 空格继续',
            'won': '通关！空格重开', 'over': '游戏结束 · 空格重开'}


class Snake:
    def __init__(self, root):
        self.root = root
        root.title('贪吃蛇')
        root.minsize(360, 300)
        w, h = root.winfo_screenwidth(), root.winfo_screenheight()
        root.geometry(f'{min(900, w*4//5)}x{min(680, h*4//5)}')
        self.canvas = tk.Canvas(root, bg='#0d1922', highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)
        self.full = False
        self.best = 0
        self.reset()
        root.bind('<Key>', self.key)
        self.canvas.bind('<Configure>', lambda e: self.draw())
        self.tick()

    def reset(self):
        self.cols, self.rows = (40, 26) if self.full else (30, 20)
        self.direction = self.next_dir = random.choice(DIRS)
        dx, dy = self.direction
        self.body = [(self.cols//2 - i*dx, self.rows//2 - i*dy) for i in range(4)]
        self.score = 0
        self.state = 'ready'
        self.spawn()

    def spawn(self):
        occupied = set(self.body)
        free = [(x, y) for x in range(self.cols) for y in range(self.rows)
                if (x, y) not in occupied]
        self.food = random.choice(free) if free else None
        if not free:
            self.state = 'won'

    def key(self, event):
        key = event.keysym.lower()
        if key == 'f11' or (key == 'escape' and self.full):
            self.full = not self.full
            self.root.attributes('-fullscreen', self.full)
            # 本局只扩不缩，避免退出全屏时裁掉蛇身或食物。
            if self.full and self.cols == 30 and self.state not in ('over', 'won'):
                self.cols, self.rows = 40, 26
                self.body = [(x+5, y+3) for x, y in self.body]
                x, y = self.food
                self.food = x+5, y+3
        elif key in ('space', 'r'):
            if key == 'r' or self.state in ('over', 'won'):
                self.reset()
            self.state = 'paused' if self.state == 'playing' else 'playing'
        elif key in KEYS and self.state == 'playing':
            dx, dy = self.direction
            if KEYS[key] != (-dx, -dy):
                self.next_dir = KEYS[key]
        self.draw()

    def tick(self):
        if self.state == 'playing':
            self.direction = self.next_dir
            dx, dy = self.direction
            x, y = self.body[0]
            head = x+dx, y+dy
            # 移动时尾格会腾空，允许蛇头进入。
            if not (0 <= head[0] < self.cols and 0 <= head[1] < self.rows) or head in self.body[:-1]:
                self.state = 'over'
            else:
                self.body.insert(0, head)
                if head == self.food:
                    self.score += 10
                    self.best = max(self.best, self.score)
                    self.spawn()
                else:
                    self.body.pop()
            self.draw()
        self.root.after(max(65, 155 - self.score//4), self.tick)

    def draw(self):
        c = self.canvas
        w, h = c.winfo_width(), c.winfo_height()
        u = max(10, min(24, w//40, h//34))
        s = min((w-2*u)/self.cols, (h-6*u)/self.rows)
        left, top = (w-self.cols*s)/2, (h-self.rows*s)/2
        c.delete('all')

        def text(y, label, size=u):
            c.create_text(w/2, y, text=label, fill='#e6fff6', font=('Arial', -size, 'bold'))

        def center(pos):
            x, y = pos
            return left+(x+.5)*s, top+(y+.5)*s

        def dot(x, y, r, color):
            c.create_oval(x-r, y-r, x+r, y+r, fill=color, outline='')

        text(top-1.5*u, f'贪吃蛇     得分 {self.score}     最高 {self.best}')
        text(h-top+1.5*u, '方向键 / WASD 移动    空格 暂停    R 重开    F11 全屏', int(.85*u))
        c.create_rectangle(left, top, w-left, h-top, fill='#142c34', outline='#46867e', width=2)
        for i in range(1, self.cols):
            c.create_line(left+i*s, top, left+i*s, h-top, fill='#1b3941')
        for i in range(1, self.rows):
            c.create_line(left, top+i*s, w-left, top+i*s, fill='#1b3941')
        if self.food:
            dot(*center(self.food), .37*s, '#ff686b')
        points = list(map(center, self.body))
        c.create_line(*points, width=.74*s, fill='#50d99b', capstyle='round', joinstyle='round')
        x, y = points[0]
        dot(x, y, .46*s, '#adf772')
        dx, dy = self.direction
        for side in (-.18, .18):
            dot(x+s*(.16*dx+side*dy), y+s*(.16*dy-side*dx), .085*s, '#09242b')
        if self.state in MESSAGES:
            text((top+h/2)/2, MESSAGES[self.state], int(1.4*u))


if __name__ == '__main__':
    window = tk.Tk()
    Snake(window)
    window.mainloop()
