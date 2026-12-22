"""Starfall: complete horizontal rows to clear them."""

import random
from functools import lru_cache

import pygame as pg

W, H = 9, 15
# Each tetromino has four cells. The first cell is its rotation pivot.
PIECES = {
    'I': ((1,0), (0,0), (2,0), (3,0)),
    'O': ((0,0), (1,0), (0,1), (1,1)),
    'T': ((1,1), (0,1), (2,1), (1,0)),
    'S': ((1,1), (0,1), (1,0), (2,0)),
    'Z': ((1,1), (2,1), (1,0), (0,0)),
    'J': ((1,1), (0,1), (2,1), (0,0)),
    'L': ((1,1), (0,1), (2,1), (2,0)),
}
COLORS = {'I':'#47dcbc', 'O':'#ffe870', 'T':'#ad8aff', 'S':'#9adf63',
          'Z':'#ff7497', 'J':'#59b9ff', 'L':'#ffb751'}


class Game:
    def __init__(self):
        self.board = {}
        self.bag = []
        self.score = self.clears = 0
        self.flash = set()
        self.state = 'ready'
        self.next = self.take()
        self.spawn()

    @property
    def level(self):
        return 1 + self.clears // 5

    def take(self):
        if not self.bag:
            self.bag = random.sample(list(PIECES), len(PIECES))
        return self.bag.pop()

    def spawn(self):
        self.kind, self.next = self.next, self.take()
        shape = PIECES[self.kind]
        left = (W - 1 - max(x for x, y in shape)) // 2
        self.active = [(x+left, y) for x, y in shape]
        self.elapsed = 0
        if not self.fits(self.active):
            self.state = 'over'

    def fits(self, cells):
        return all(0 <= x < W and 0 <= y < H and (x, y) not in self.board for x, y in cells)

    def move(self, dx=0, dy=0, rotate=False):
        if self.state != 'play' or self.flash:
            return False
        if not rotate:
            target = [(x+dx, y+dy) for x, y in self.active]
            if not self.fits(target):
                return False
            self.active = target
            return True
        if self.kind == 'O':
            return True
        px, py = self.active[0]
        cells = [(px+py-y, py+x-px) for x, y in self.active]
        # Keep the pivot fixed unless a wall, floor or neighbour blocks the turn.
        for i, j in ((0,0), (-1,0), (1,0), (0,-1), (0,1), (-2,0), (2,0), (0,-2), (0,2)):
            target = [(x+i, y+j) for x, y in cells]
            if self.fits(target):
                self.active = target
                return True
        return False

    def landing(self):
        cells = self.active
        while self.fits(below := [(x, y+1) for x, y in cells]):
            cells = below
        return cells

    def lock(self):
        self.board.update(dict.fromkeys(self.active, self.kind))
        self.active = []
        self.flash = {y for y in range(H) if all((x, y) in self.board for x in range(W))}
        self.elapsed = 0
        if self.flash:
            self.score += 100 * len(self.flash) * self.level
            self.clears += len(self.flash)
        else:
            self.spawn()

    def update(self, ms, soft=False):
        if self.state != 'play':
            return
        self.elapsed += ms
        if self.flash:
            if self.elapsed >= 220:
                # Move each surviving row down once per cleared row below it.
                self.board = {
                    (x, y + sum(row > y for row in self.flash)): kind
                    for (x, y), kind in self.board.items() if y not in self.flash
                }
                self.flash.clear()
                self.spawn()
        elif self.elapsed >= (50 if soft else max(105, 680-55*(self.level-1))):
            self.elapsed = 0
            if not self.move(dy=1):
                self.lock()

    def key(self, key):
        if key == pg.K_r or (self.state == 'over' and key in (pg.K_SPACE, pg.K_RETURN)):
            self.__init__()
            self.state = 'play'
        elif key in (pg.K_p, pg.K_RETURN) or (key == pg.K_SPACE and self.state != 'play'):
            if self.state != 'over':
                self.state = 'paused' if self.state == 'play' else 'play'
        elif self.state == 'play' and not self.flash:
            if key in (pg.K_LEFT, pg.K_a, pg.K_RIGHT, pg.K_d):
                self.move(dx=-1 if key in (pg.K_LEFT, pg.K_a) else 1)
            elif key in (pg.K_DOWN, pg.K_s):
                self.move(dy=1)
                self.elapsed = 0
            elif key in (pg.K_UP, pg.K_w):
                self.move(rotate=True)
            elif key == pg.K_SPACE:
                self.active = self.landing()
                self.lock()


@lru_cache(maxsize=32)
def font(size):
    return pg.font.Font(None, size)


def draw(screen, g, best):
    screen.fill('#0b1022')
    w, h = screen.get_size()
    s = max(1, min(w//18, h//17))
    left, top = (w-16*s)//2, (h-H*s)//2
    panel = left+13*s

    def text(label, y, size=.68, color='#e9f2ff', x=panel):
        img = font(max(8, int(size*s))).render(label, True, color)
        screen.blit(img, img.get_rect(center=(x, top+y*s)))

    def tile(x, y, color, ghost=False):
        box = pg.Rect(left+x*s+1, top+y*s+1, max(1,s-2), max(1,s-2))
        pg.draw.rect(screen, color, box, max(1,s//18) if ghost else 0, border_radius=s//5)
        if not ghost:
            pg.draw.line(screen, '#ffffff', (box.x+s//5, box.y+s//7),
                         (box.x+s//2, box.y+s//7), max(1,s//16))

    for x in range(W):
        for y in range(H):
            pg.draw.rect(screen, '#192742', (left+x*s, top+y*s, s-1, s-1))
    for (x, y), kind in g.board.items():
        tile(x, y, '#fffbe1' if y in g.flash else COLORS[kind])
    if g.active and g.state != 'over':
        for pos in g.landing():
            tile(*pos, COLORS[g.kind], True)
        for pos in g.active:
            tile(*pos, COLORS[g.kind])

    text('STARFALL', .65, 1.18, '#ffe488')
    text('SCORE', 2, .59, '#93aed4')
    text(f'{g.score:06}', 2.96, 1.27)
    text(f'BEST  {best:06}', 4, .64, '#60dfc8')
    text(f'LEVEL {g.level}   /   {g.clears} LINES', 5, .54)
    text('NEXT', 6.4, .67, '#ffe488')
    piece = PIECES[g.next]
    for x, y in piece:
        tile(12.5+x-max(i for i,j in piece)/2, 8+y-max(j for i,j in piece)/2, COLORS[g.next])
    for n, line in enumerate(('A D    Move', 'W    Rotate', 'S    Soft drop', 'Space    Drop', 'P    Pause     R    Restart', 'F11    Fullscreen')):
        text(line, 10.8+n*.77, .58, '#b7c9e6')
    if g.state != 'play':
        title = {'ready':'FILL A ROW', 'over':'GAME OVER', 'paused':'PAUSED'}[g.state]
        pg.draw.rect(screen, '#0b1022', (left, top+6*s, W*s, 3*s))
        text(title, 7, .94, '#ffe488', left+4.5*s)
        text('Press Space', 8.1, .68, '#ffffff', left+4.5*s)


def main():
    pg.display.init()
    pg.font.init()
    font.cache_clear()
    pg.display.set_caption('Starfall | 星落方阵')
    w, h = pg.display.get_desktop_sizes()[0]
    size = min(880, int(w*.85)), min(800, int(h*.85))
    screen = pg.display.set_mode(size, pg.RESIZABLE)
    clock, g = pg.time.Clock(), Game()
    best = repeat = 0
    full = False
    while True:
        ms = min(clock.tick(60), 100)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
            if event.type == pg.WINDOWFOCUSLOST and g.state == 'play':
                g.state = 'paused'
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_F11 or (full and event.key == pg.K_ESCAPE):
                    full = not full
                    screen = pg.display.set_mode((0,0), pg.FULLSCREEN) if full else pg.display.set_mode(size, pg.RESIZABLE)
                else:
                    g.key(event.key)
                    repeat = 180
        keys = pg.key.get_pressed()
        dx = int(keys[pg.K_RIGHT] or keys[pg.K_d]) - int(keys[pg.K_LEFT] or keys[pg.K_a])
        repeat -= ms
        if dx and repeat <= 0:
            g.move(dx=dx)
            repeat = 70
        g.update(ms, keys[pg.K_DOWN] or keys[pg.K_s])
        best = max(best, g.score)
        draw(screen, g, best)
        pg.display.flip()


if __name__ == '__main__':
    try:
        main()
    finally:
        pg.quit()
