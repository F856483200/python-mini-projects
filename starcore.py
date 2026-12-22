"""Starcore: slide number tiles around a fixed star and reach 2048."""

import random
from functools import lru_cache
from math import cos, sin, tau

import pygame as pg

CORE = (2, 2)
CELLS = [(x, y) for y in range(5) for x in range(5) if (x, y) != CORE]
BONUS = {(1, 2), (3, 2), (2, 1), (2, 3)}
KEYS = {(pg.K_LEFT, pg.K_a): 'left', (pg.K_RIGHT, pg.K_d): 'right',
        (pg.K_UP, pg.K_w): 'up', (pg.K_DOWN, pg.K_s): 'down'}
COLORS = ['#a4eee1', '#61d8f5', '#75a7ff', '#ad94ff', '#ea93ef', '#ff86ac',
          '#ff997c', '#ffc465', '#ffe783', '#bbef73', '#fff6c2']


def lanes(direction):
    # Read each lane from its destination edge. The star splits the middle lane.
    order = range(4, -1, -1) if direction in ('right', 'down') else range(5)
    for i in range(5):
        line = [(i, j) if direction in ('up', 'down') else (j, i) for j in order]
        if i == 2:
            yield line[:2]
            yield line[3:]
        else:
            yield line


def slide(board, direction):
    result, paths, merged = {}, [], set()
    for lane in lanes(direction):
        target = 0
        for src in lane:
            if src not in board:
                continue
            value = board[src]
            previous = lane[target-1] if target else None
            if previous not in merged and result.get(previous) == value:
                dest = previous
                result[dest] *= 2
                merged.add(dest)
            else:
                dest = lane[target]
                result[dest] = value
                target += 1
            paths.append((src, dest, value))
    return result, paths, merged


class Game:
    def __init__(self):
        self.score = self.moves = 0
        self.board = {}
        self.undo = None
        self.state = 'play'
        self.paths, self.merged = [], set()
        self.age = 300
        for _ in range(4):
            self.spawn()

    def spawn(self):
        self.new = random.choice([p for p in CELLS if p not in self.board])
        self.board[self.new] = 2 if random.random() < .9 else 4

    def blocked(self):
        return all(slide(self.board, d)[0] == self.board for d in KEYS.values())

    def move(self, direction):
        if self.state != 'play':
            return
        board, paths, merged = slide(self.board, direction)
        if board == self.board:
            return
        self.undo = self.board, self.score, self.moves
        self.board, self.paths, self.merged = board, paths, merged
        self.age = 0
        self.moves += 1
        self.score += sum(board[p] * (2 if p in BONUS else 1) for p in merged)
        self.spawn()
        if max(self.undo[0].values()) < 2048 <= max(board.values()):
            self.state = 'won'
        elif self.blocked():
            self.state = 'over'

    def key(self, key):
        if key == pg.K_r or (key == pg.K_SPACE and self.state == 'over'):
            self.__init__()
        elif key in (pg.K_u, pg.K_BACKSPACE) and self.undo:
            self.board, self.score, self.moves = self.undo
            self.undo, self.age, self.state = None, 300, 'play'
        elif key == pg.K_SPACE and self.state == 'won':
            self.state = 'over' if self.blocked() else 'play'
        else:
            for keys, direction in KEYS.items():
                if key in keys:
                    self.move(direction)


@lru_cache(maxsize=32)
def font(size):
    return pg.font.Font(None, size)


def draw(canvas, g, best):
    canvas.fill('#0b1125')

    def text(label, x, y, size=26, color='#edf4ff'):
        image = font(size).render(str(label), True, color)
        canvas.blit(image, image.get_rect(center=(x, y)))

    def center(x, y):
        return round(92+x*120), round(100+y*120)

    def tile(pos, value, scale=1):
        rect = pg.Rect(0, 0, 110*scale, 110*scale)
        rect.center = center(*pos)
        color = COLORS[min(value.bit_length()-2, len(COLORS)-1)]
        pg.draw.rect(canvas, color, rect, border_radius=18)
        size = min(62, 186//len(str(value)))
        text(value, *rect.center, max(10, int(size*scale)), '#101c35')

    for pos in CELLS:
        rect = pg.Rect(0, 0, 110, 110)
        rect.center = center(*pos)
        pg.draw.rect(canvas, '#1c2b49', rect, border_radius=18)
        if pos in BONUS:
            pg.draw.rect(canvas, '#fbc66a', rect.inflate(6, 6), 3, border_radius=20)
    cx, cy = center(*CORE)
    star = []
    for i in range(10):
        r = 45 if i%2 == 0 else 21
        star.append((cx+r*sin(i*tau/10), cy-r*cos(i*tau/10)))
    pg.draw.polygon(canvas, '#ffcd63', star)
    text('x2', cx, cy+2, 26, '#38293d')

    if g.age < 115:
        t = 1-(1-g.age/115)**3
        for (x, y), (a, b), value in g.paths:
            tile((x+(a-x)*t, y+(b-y)*t), value)
    else:
        t = min(1, (g.age-115)/125)
        for pos, value in g.board.items():
            scale = .6+.4*t if pos == g.new else 1
            if pos in g.merged:
                scale += .09*sin(t*tau/2)
            tile(pos, value, scale)

    panel = 767
    text('STARCORE', panel, 74, 45, '#ffda81')
    text('GOAL   /   2048', panel, 115, 25, '#adbfdd')
    text('SCORE', panel, 195, 25, '#adbfdd')
    text(g.score, panel, 241, 58)
    text(f'BEST   {best}', panel, 291, 28, '#85f0ce')
    text(f'MOVES   {g.moves}', panel, 333)
    text('Gold border = 2x', panel, 411, 28, '#ffda81')
    for i, label in enumerate(('WASD  /  Swipe', 'U   Undo', 'R   Restart', 'F11   Fullscreen')):
        text(label, panel, 484+i*40, 25, '#adbfdd')
    if g.state != 'play' and g.age >= 240:
        won = g.state == 'won'
        pg.draw.rect(canvas, '#101a30', (80, 268, 504, 144), border_radius=20)
        text('2048!' if won else 'No moves left', cx, 318, 52, '#ffda81')
        text('Space to continue' if won else 'U to undo  /  Space to restart', cx, 369, 29)


def main():
    pg.display.init()
    pg.font.init()
    pg.display.set_caption('Starcore | 星核合数')
    w, h = pg.display.get_desktop_sizes()[0]
    size = min(900, int(w*.85)), min(680, int(h*.85))
    screen = pg.display.set_mode(size, pg.RESIZABLE)
    canvas = pg.Surface((900, 680))
    clock, game = pg.time.Clock(), Game()
    full, start, best = False, None, 0
    while True:
        game.age += clock.tick(60)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_F11 or (full and event.key == pg.K_ESCAPE):
                    full = not full
                    screen = pg.display.set_mode((0,0), pg.FULLSCREEN) if full else pg.display.set_mode(size, pg.RESIZABLE)
                else:
                    game.key(event.key)
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                start = event.pos
            elif event.type == pg.MOUSEBUTTONUP and event.button == 1 and start:
                dx, dy = event.pos[0]-start[0], event.pos[1]-start[1]
                start = None
                if max(abs(dx), abs(dy)) >= 18:
                    if abs(dx) > abs(dy):
                        game.move('right' if dx > 0 else 'left')
                    else:
                        game.move('down' if dy > 0 else 'up')
            best = max(best, game.score)
        draw(canvas, game, best)
        screen.fill('#0b1125')
        area = canvas.get_rect().fit(screen.get_rect())
        screen.blit(pg.transform.smoothscale(canvas, area.size), area)
        pg.display.flip()


if __name__ == '__main__':
    try:
        main()
    finally:
        pg.quit()
