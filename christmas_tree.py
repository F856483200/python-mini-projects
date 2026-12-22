"""Particle Christmas tree. Space: scatter, arrows: rotate, F11: fullscreen."""

import argparse
from math import cos, sin, tau
from pathlib import Path

import numpy as np
import pygame as pg

ROOT = Path(__file__).resolve().parent
GOLD = (255, 202, 94)
LIGHTS = [GOLD, (255, 67, 86), (100, 220, 255), (255, 245, 190)]


def photos(folder, limit):
    cards = []
    for path in sorted(folder.glob('*')):
        if len(cards) >= limit:
            break
        if path.suffix.lower() not in {'.png', '.jpg', '.jpeg', '.webp'}:
            continue
        try:
            image = pg.image.load(path).convert()
            crop = image.get_rect()
            crop.size = (min(crop.size),) * 2
            crop.center = image.get_rect().center
            card = pg.Surface((220, 248), pg.SRCALPHA)
            card.fill('#fff6df')
            card.blit(pg.transform.smoothscale(image.subsurface(crop), (200, 200)), (10, 10))
            cards.append(card)
        except (pg.error, OSError) as exc:
            print(path, exc)
    return cards


class Tree:
    def __init__(self, cards):
        self.cards = cards
        u = np.linspace(-1, 1, 48)
        fade = (1-u[:, None]**2)*(1-u**2)
        self.halo = pg.surfarray.make_surface((fade[..., None]*[126, 93, 48]).astype('uint8'))
        self.scatter = False
        self.spread = self.angle = self.time = 0
        rng = np.random.default_rng()
        n = 48000
        # A layered cone, with the last 6,000 points tracing a golden spiral.
        h, a, r, phase = rng.random((4, n), dtype=np.float32)
        h **= .62
        a *= tau
        r = (.02 + .29*h) * (.62 + .38*r) * (.78 + .22*((h*7) % 1))
        ribbon = slice(-6000, None)
        a[ribbon] = h[ribbon]*tau*5 + phase[ribbon]*.23
        r[ribbon] = .026 + .29*h[ribbon] + rng.normal(0, .005, 6000)
        self.x, self.y, self.z = r*np.sin(a), .69*h-.34, r*np.cos(a)
        self.phase = phase*tau
        self.cloud = rng.uniform(-.46, .46, (3, n)).astype('f')
        self.colors = np.array([[25, 186, 136], [48, 239, 163], [154, 255, 210], GOLD], 'f')[rng.choice(4, n, p=[.45,.35,.15,.05])]
        self.colors[ribbon] = GOLD
        self.snow = rng.random((320, 3))
        self.decor = [(i/22, (i*.382 + rng.uniform(-.04, .04)) % 1) for i in range(22)]

    def draw(self, screen):
        w, h = screen.get_size()
        s = min(w, h)
        cx, cy = w//2, h//2
        t, k, a = self.time, self.spread, self.angle
        screen.fill('#030815')
        for i, (x, y, speed) in enumerate(self.snow):
            p = (int((x+.018*sin(t+10*y))%1*w), int((y+t*(.02+.06*speed))%1*h))
            pg.draw.circle(screen, GOLD if i%5 == 0 else '#b5cce0', p, 1+int(speed**4*2))

        # Rotate in 3D and interpolate toward each particle's scattered position.
        x, y, z = self.cloud*k
        x += self.x*(1-k)
        y += self.y*(1-k)
        z += self.z*(1-k)
        depth = z*cos(a) - x*sin(a)
        px = (cx+s*(x*cos(a)+z*sin(a))*(1-.28*k)).astype(int)
        py = (cy+s*(y+.12*depth)).astype(int)
        pulse = .78 + .22*np.sin(3*t+self.phase)
        bright = pulse*np.clip(.65+depth*2, .12, 1)
        pixels = pg.surfarray.pixels3d(screen)
        pixels[px.clip(0,w-1), py.clip(0,h-1)] = self.colors*bright[:, None]
        del pixels
        for i in range(0, 42000, 157):
            if depth[i] > 0:
                pg.draw.circle(screen, LIGHTS[i%4], (px[i], py[i]), max(1, int(s*.004*pulse[i])))

        # Star and four-point glints.
        top = cy-.35*s
        radius = s*(.047+.003*sin(3*t))
        star = []
        for i in range(10):
            r = radius*(.45 if i%2 else 1)
            star.append((cx+sin(i*tau/10)*r, top-cos(i*tau/10)*r))
        pg.draw.polygon(screen, GOLD, star)
        for i in range(0, 48000, 511):
            if pulse[i] > .98:
                x0, y0 = int(px[i]), int(py[i])
                d = int(s*.011)
                pg.draw.line(screen, '#ffedba', (x0-d,y0), (x0+d,y0))
                pg.draw.line(screen, '#ffffff', (x0,y0-d), (x0,y0+d))

        # Bloom before the decorations so highlights don't wash out the prints.
        for scale in (6, 24):
            glow = pg.transform.smoothscale(screen, (max(1,w//scale), max(1,h//scale)))
            glow.fill((196, 180, 148), special_flags=pg.BLEND_RGB_MULT)
            screen.blit(pg.transform.smoothscale(glow, (w,h)), (0,0), special_flags=pg.BLEND_RGB_ADD)
        for i in range(10):
            pg.draw.polygon(screen, '#fff3ad' if i%2 else GOLD, [(cx,top), star[i], star[i-1]])

        for i, (level, theta) in enumerate(self.decor):
            theta = theta*tau+a
            if cos(theta) < 0:
                continue
            x0 = int(cx+s*(.07+.27*level+.1*k)*sin(theta))
            y0 = int(cy+s*(.57*level-.21+.016*sin(t+i)))
            d = max(4, int(s*.012))
            if i%2:
                pg.draw.rect(screen, '#eb3453', (x0-d,y0-d,2*d,2*d))
                for dx, dy in [(d,0), (0,d)]:
                    pg.draw.line(screen, GOLD, (x0-dx,y0-dy), (x0+dx,y0+dy), max(1,d//3))
            else:
                pg.draw.polygon(screen, '#fff3ce', [(x0+dx*d,y0+dy*d) for dx,dy in [(-2,-1),(2,1),(2,-1),(-2,1)]])
                pg.draw.circle(screen, '#ff4165', (x0,y0), d)

        # Each card turns edge-on, then shows an upright print on its reverse.
        for i, card in enumerate(self.cards):
            theta = a+i*2.4
            level = (i+.5)/len(self.cards)
            face = cos(theta)
            size = max(2, s*(.105+.03*face))
            pos = (cx+s*(.19+.19*level+.06*k)*sin(theta), cy+s*(.58*level-.24+.018*sin(t+i)))
            img = pg.transform.smoothscale(card, (max(1,int(size*(.24+.76*abs(face)))), int(size*1.13)))
            img = pg.transform.rotate(img, 9*sin(theta+t*.45))
            rect = img.get_rect(center=pos)
            area = rect.inflate(int(size*.7), int(size*.7))
            screen.blit(pg.transform.smoothscale(self.halo, area.size), area, special_flags=pg.BLEND_RGB_ADD)
            screen.blit(img, rect)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--photos', type=Path, default=ROOT/'photos')
    parser.add_argument('--count', type=int, default=8)
    args = parser.parse_args()
    pg.display.init()
    pg.display.set_caption('Christmas Tree  |  Space: scatter   Left/Right: rotate   F11: fullscreen')
    w, h = pg.display.get_desktop_sizes()[0]
    size = min(1080, int(w*.85)), min(800, int(h*.85))
    screen = pg.display.set_mode(size, pg.RESIZABLE)
    tree = Tree(photos(args.photos, args.count))
    clock = pg.time.Clock()
    full = False
    try:
        while True:
            dt = min(.1, clock.tick(60)/1000)
            for e in pg.event.get():
                if e.type == pg.QUIT:
                    return
                if e.type == pg.KEYDOWN:
                    if e.key == pg.K_SPACE:
                        tree.scatter = not tree.scatter
                    elif e.key == pg.K_ESCAPE and not full:
                        return
                    elif e.key in (pg.K_F11, pg.K_ESCAPE):
                        full = not full
                        screen = pg.display.set_mode((0,0), pg.FULLSCREEN) if full else pg.display.set_mode(size, pg.RESIZABLE)
            keys = pg.key.get_pressed()
            tree.time += dt
            tree.angle += dt*(.22+1.6*(keys[pg.K_RIGHT]-keys[pg.K_LEFT]))
            tree.spread += (tree.scatter-tree.spread)*min(1, 4*dt)
            tree.draw(screen)
            pg.display.flip()
    finally:
        pg.quit()


if __name__ == '__main__':
    main()
