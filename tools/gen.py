"""Draws every pixel-art GIF in ../assets. Run: python tools/gen.py

Everything is drawn on a small canvas and scaled up with nearest-neighbour, so one
logical pixel stays one crisp square. All art here is original.
"""
import math, os, random
from PIL import Image

VERSION = 'v6'  # bump on every art change: GitHub's raw redirect drops ?query, so a new folder is the only cache-buster
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', VERSION)

PAL = {
    'k': '#0b0a14', 'n0': '#0f0d1f', 'n1': '#17132e', 'n2': '#221a45', 'n3': '#2f2260',
    'mf': '#2a2150', 'mn': '#1c1638',
    'p': '#5b3fb5', 'm': '#a855f7', 'pk': '#ff4f9a', 'r': '#ff3b3b', 'od': '#c4521a',
    'o': '#ff8a2b', 'y': '#ffd23f', 'g': '#3ddc84', 'gd': '#1e8f5a', 't': '#2ad4c0',
    'c': '#6fe7ff', 'b': '#3d7bff', 'bd': '#2346a8', 'w': '#f5f3ff', 'l': '#c9c6e6',
    'gr': '#8a87b0', 'd': '#4a4670', 'dd': '#2c2948', 'br': '#8b5a2b', 'brd': '#5a3a1c',
    'yd': '#d49a0a', 'yl': '#fff3a6',
    'w1': '#142a55', 'w2': '#1b3d78', 'w3': '#245a99', 's1': '#e0b26a', 's2': '#b8843f',
}
COL = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in PAL.items()}
_flat = []
for v in COL.values():
    _flat += v
_flat += list(COL['k']) * (256 - len(COL))
PALIMG = Image.new('P', (1, 1))
PALIMG.putpalette(_flat)
TAU = 2 * math.pi

FONT_SRC = {
 'A': ".###.|#...#|#...#|#####|#...#|#...#|#...#", 'B': "####.|#...#|#...#|####.|#...#|#...#|####.",
 'C': ".###.|#...#|#....|#....|#....|#...#|.###.", 'D': "####.|#...#|#...#|#...#|#...#|#...#|####.",
 'E': "#####|#....|#....|####.|#....|#....|#####", 'F': "#####|#....|#....|####.|#....|#....|#....",
 'G': ".###.|#...#|#....|#.###|#...#|#...#|.####", 'H': "#...#|#...#|#...#|#####|#...#|#...#|#...#",
 'I': ".###.|..#..|..#..|..#..|..#..|..#..|.###.", 'J': "..###|...#.|...#.|...#.|...#.|#..#.|.##..",
 'K': "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#", 'L': "#....|#....|#....|#....|#....|#....|#####",
 'M': "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#", 'N': "#...#|#...#|##..#|#.#.#|#..##|#...#|#...#",
 'O': ".###.|#...#|#...#|#...#|#...#|#...#|.###.", 'P': "####.|#...#|#...#|####.|#....|#....|#....",
 'Q': ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#", 'R': "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
 'S': ".####|#....|#....|.###.|....#|....#|####.", 'T': "#####|..#..|..#..|..#..|..#..|..#..|..#..",
 'U': "#...#|#...#|#...#|#...#|#...#|#...#|.###.", 'V': "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
 'W': "#...#|#...#|#...#|#.#.#|#.#.#|#.#.#|.#.#.", 'X': "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
 'Y': "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..", 'Z': "#####|....#|...#.|..#..|.#...|#....|#####",
 '0': ".###.|#...#|#..##|#.#.#|##..#|#...#|.###.", '1': "..#..|.##..|..#..|..#..|..#..|..#..|.###.",
 '2': ".###.|#...#|....#|...#.|..#..|.#...|#####", '3': "####.|....#|....#|.###.|....#|....#|####.",
 '4': "...#.|..##.|.#.#.|#..#.|#####|...#.|...#.", '5': "#####|#....|####.|....#|....#|#...#|.###.",
 '6': ".###.|#....|#....|####.|#...#|#...#|.###.", '7': "#####|....#|...#.|..#..|.#...|.#...|.#...",
 '8': ".###.|#...#|#...#|.###.|#...#|#...#|.###.", '9': ".###.|#...#|#...#|.####|....#|....#|.###.",
 '-': ".....|.....|.....|.###.|.....|.....|.....", '.': ".....|.....|.....|.....|.....|.....|..#..",
 ':': ".....|..#..|.....|.....|.....|..#..|.....", '!': "..#..|..#..|..#..|..#..|..#..|.....|..#..",
 '+': ".....|..#..|..#..|#####|..#..|..#..|.....", '/': "....#|....#|...#.|..#..|.#...|#....|#....",
 '>': ".#...|..#..|...#.|....#|...#.|..#..|.#...", '<': "...#.|..#..|.#...|#....|.#...|..#..|...#.",
 '_': ".....|.....|.....|.....|.....|.....|#####", '*': ".....|..#..|#.#.#|.###.|#.#.#|..#..|.....",
 '@': ".....|.#.#.|#####|#####|.###.|..#..|.....", ' ': ".....|.....|.....|.....|.....|.....|.....",
 "'": "..#..|..#..|.#...|.....|.....|.....|.....", '?': ".###.|#...#|....#|...#.|..#..|.....|..#..", ',': ".....|.....|.....|.....|.....|..#..|.#...",
 '=': ".....|.....|#####|.....|#####|.....|.....", '#': ".#.#.|#####|.#.#.|.#.#.|.#.#.|#####|.#.#.",
}
FONT = {k: v.split('|') for k, v in FONT_SRC.items()}


class Cv:
    def __init__(s, w, h, bg='n0'):
        s.w, s.h = w, h
        s.im = Image.new('RGB', (w, h), COL[bg])
        s.pix = s.im.load()
        s.ox = s.oy = 0
        s.clip = (0, 0, w, h)

    def at(s, ox, oy, w, h):
        s.ox, s.oy = ox, oy
        s.clip = (ox, oy, ox + w, oy + h)
        return s

    def reset(s):
        s.ox = s.oy = 0
        s.clip = (0, 0, s.w, s.h)

    def px(s, x, y, k):
        if k is None:
            return
        x, y = int(round(x)) + s.ox, int(round(y)) + s.oy
        x0, y0, x1, y1 = s.clip
        if x0 <= x < x1 and y0 <= y < y1:
            s.pix[x, y] = COL[k]

    def get(s, x, y):
        return s.pix[int(x) + s.ox, int(y) + s.oy]

    def rect(s, x, y, w, h, k):
        for j in range(int(h)):
            for i in range(int(w)):
                s.px(x + i, y + j, k)

    def frame(s, x, y, w, h, k):
        for i in range(w):
            s.px(x + i, y, k); s.px(x + i, y + h - 1, k)
        for j in range(h):
            s.px(x, y + j, k); s.px(x + w - 1, y + j, k)

    def line(s, x0, y0, x1, y1, k):
        x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            s.px(x0, y0, k)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def ell(s, cx, cy, rx, ry, k):
        for y in range(int(cy - ry - 1), int(cy + ry + 2)):
            for x in range(int(cx - rx - 1), int(cx + rx + 2)):
                if ((x - cx) / (rx + .5)) ** 2 + ((y - cy) / (ry + .5)) ** 2 <= 1:
                    s.px(x, y, k)

    def sprite(s, x, y, rows, cmap=None, sc=1, flip=False):
        for j, row in enumerate(rows):
            if flip:
                row = row[::-1]
            for i, ch in enumerate(row):
                if ch == '.':
                    continue
                k = (cmap or {}).get(ch, ch)
                s.rect(x + i * sc, y + j * sc, sc, sc, k)

    def text(s, x, y, txt, k, sc=1, shadow=None):
        for n, ch in enumerate(txt.upper()):
            g = FONT.get(ch, FONT['?'])
            gx = x + n * 6 * sc
            for j, row in enumerate(g):
                for i, b in enumerate(row):
                    if b == '#':
                        if shadow:
                            s.rect(gx + i * sc + sc, y + j * sc + sc, sc, sc, shadow)
                        s.rect(gx + i * sc, y + j * sc, sc, sc, k if isinstance(k, str) else k(n))


def tw(txt, sc=1):
    return len(txt) * 6 * sc - sc


def save(name, frames, ms=80, scale=4):
    ims = [f.im.quantize(palette=PALIMG, dither=Image.Dither.NONE) for f in frames]
    ims = [i.resize((i.width * scale, i.height * scale), Image.NEAREST) for i in ims]
    path = os.path.join(OUT, name)
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=ms, loop=0, optimize=False)
    print(f'{name:28s} {ims[0].width}x{ims[0].height} {len(ims):3d}f {os.path.getsize(path) // 1024:5d} KB')
    return ims


def hsh(*a):
    h = 2166136261
    for v in a:
        h = ((h ^ (int(v) & 0xffffffff)) * 16777619) & 0xffffffff
    return h


# ---------------------------------------------------------------- sprites

MOUSE = [  # a white Scyrox V8: wheel, split buttons, two side buttons on the left
    ".....kkkk.....",
    "...kkwwdwkk...",
    "..kwhwwdwwwk..",
    "..khwwwkwwwk..",
    ".kdwwwwkwwwwk.",
    ".kwwwwwwwwwwk.",
    ".kdwwewwwewwk.",
    ".kwwwewwwewwk.",
    ".kwwwwwwwwwwk.",
    ".kwwwwwmmwwwk.",
    ".klwwwwwwwwlk.",
    "..klwwwwwwlk..",
    "...kllllllk...",
    "....kkkkkk....",
]
MOUSE_BLINK = {6: ".kdwwwwwwwwwk.", 7: ".kwwkkwwwkkwk."}
MOUSE_MAP = {'e': 'k', 'm': 'pk', 'w': 'y', 'l': 'yd', 'h': 'yl'}  # a yellow one
FEET = ["....kk..kk....", "...kk....kk..."]
# a flexing arm (left side), drawn under the body so the shell outline wins
ARM = [  # double-biceps pose, left arm; cols 9-10 overlap the shell so the shoulder joins it
    ".kkk.......",
    "kwhwk......",
    "kwwwk......",
    "kwwwk......",
    ".kwwk.kkk..",
    ".kwwkkwhwk.",
    ".kwwlkwwwwk",
    ".kwwwwwwwww",
    "kwwwwwwwwww",
    "kwlwwwwwllw",
    ".kllllllkk.",
    "..kkkkkk...",
]


def draw_mouse(c, x, y, f, sc=1, blink=False, run=True, cable=True):
    rows = list(MOUSE)
    if blink:
        rows[6] = MOUSE_BLINK[6]
        rows[7] = MOUSE_BLINK[7]
    rows.append(FEET[(f // 3) % 2] if run else FEET[0])
    if cable:
        # the cord comes out of the top and trails behind, wobbling
        pts = []
        for i in range(10):
            pts.append((x + (6 - i * 1.2) * sc, y + (-1 - 2.2 * math.sin(i * .7 - f * .6) * min(1, i / 3)) * sc))
        for a, b in zip(pts, pts[1:]):
            for t in range(sc):
                c.line(a[0], a[1] + t, b[0], b[1] + t, 'gr')
    pump = 0 if run else -((f // 8) % 2)
    c.sprite(x, y, rows, MOUSE_MAP, sc)
    c.sprite(x - 8 * sc, y + (1 + pump) * sc, ARM, MOUSE_MAP, sc=sc)
    c.sprite(x + 11 * sc, y + (1 + pump) * sc, ARM, MOUSE_MAP, sc=sc, flip=True)


FLAME = [
    ["..r..", ".rr..", ".ror.", "rooor", "royor", "royyr", ".ryr."],
    ["...r.", "..rr.", ".ror.", "roorr", "royor", "ryyor", ".ryr."],
    [".r...", ".rr..", "rorr.", "rooor", "royor", "royyr", ".ryr."],
]


def draw_fire(c, x, y, f, sc=1):
    c.sprite(x, y, FLAME[(f // 2) % 3], sc=sc)


BUG = [
    "...kk...",
    "..krrk.k",
    ".krkrrkk",
    "kkrrkrrk",
    ".krrrrk.",
]
BUG_LEGS = ["..k.k.k.", ".k.k.k.."]

ROBOT = [
    "....y....",
    "....k....",
    ".kkkkkkk.",
    ".kcwcwck.",
    ".kckckck.",
    ".kcccccк.".replace('к', 'k'),
    "..kkkkk..",
    ".kbbbbbk.",
    ".kbmbmbk.",
]
ROBOT_FEET = ["..kk.kk..", ".kk...kk."]

ARROW = ["k....", "kk...", "kwk..", "kwwk.", "kwwwk", "kwkk.", "k..k."]
CHECK = [
    ".........kk",
    "........kgk",
    ".......kgk.",
    "kk....kgk..",
    "kgk..kgk...",
    ".kgkkgk....",
    "..kggk.....",
    "...kk......",
]


def twinkle_stars(c, f, n, w, h, seed, N):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.randrange(w), rnd.randrange(h)
        ph = rnd.random()
        v = (math.sin(TAU * (f / N * rnd.choice((1, 2)) + ph)) + 1) / 2
        k = 'w' if v > .8 else ('l' if v > .45 else ('gr' if v > .2 else None))
        if k:
            c.px(x, y, k)
            if v > .93 and i % 4 == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    c.px(x + dx, y + dy, 'gr')


# ------------------------------------------------------- 48x48 scenes

def a_crab(c, f, N):
    T = TAU * f / N
    for y in range(48):
        k = 'w3' if y < 9 else 'w2' if y < 22 else 'w1'
        if y in (9, 22) and True:
            for x in range(48):
                c.px(x, y, ('w3' if y == 9 else 'w2') if x % 2 else k)
            continue
        c.rect(0, y, 48, 1, k)
    for i in range(5):  # light rays
        x0 = (i * 13 + f // 4) % 60 - 6
        for y in range(0, 20):
            if (y + i) % 3 == 0:
                c.px(x0 + y // 2, y, 'w3')
    for side, x0 in ((0, 4), (1, 43)):  # seaweed
        for y in range(22, 41):
            sw = round(1.6 * math.sin(T + y * .35 + side))
            c.px(x0 + sw, y, 'g' if y % 3 else 'gd')
            c.px(x0 + sw + 1, y, 'gd')
    for i, (bx, off) in enumerate(((8, 0), (38, 17), (30, 29), (15, 9))):
        by = 40 - ((f * 44 // N * 2 + off) % 44)
        bx2 = bx + round(math.sin(T * 2 + i))
        for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            c.px(bx2 + dx, by + dy, 'c')
        c.px(bx2, by, 'w3')
    c.rect(0, 40, 48, 8, 's1')
    for x in range(48):
        for y in range(40, 48):
            if hsh(x, y) % 9 == 0:
                c.px(x, y, 's2')
    cx = 24 + round(5 * math.sin(T))
    c.ell(cx, 41, 8, 1, 's2')
    for side in (-1, 1):  # legs
        for i in range(3):
            sx = cx + side * (5 + i * 2)
            up = (f // 2 + i + (side > 0)) % 2
            c.line(sx, 36, sx + side * 3, 40 - up, 'k')
            c.px(sx + side * 3, 40 - up, 'od')
    c.ell(cx, 33, 9, 5, 'k')
    c.ell(cx, 33, 8, 4, 'od')
    c.ell(cx, 32, 8, 3, 'o')
    for i in range(-4, 3):
        c.px(cx + i, 29, 'y') if i % 3 else None
    for side in (-1, 1):  # eyes on stalks
        ex = cx + side * 3
        c.px(ex, 28, 'k'); c.px(ex, 27, 'k')
        c.rect(ex - 1, 24, 3, 3, 'w')
        c.frame(ex - 2, 23, 5, 5, 'k')
        if f % N in (N - 3, N - 2):
            c.rect(ex - 1, 25, 3, 1, 'k')
        else:
            c.px(ex + (1 if math.cos(T) > 0 else 0), 25, 'k')
    for dx, dy in ((-2, 34), (-1, 35), (0, 35), (1, 35), (2, 34)):
        c.px(cx + dx, dy, 'k')
    snap = (f // 4) % 2
    for side in (-1, 1):  # claws
        ax, ay = cx + side * 8, 31
        clx, cly = cx + side * 13, 23 - snap
        c.line(ax, ay, clx, cly + 2, 'k')
        c.line(ax, ay - 1, clx, cly + 1, 'od')
        c.ell(clx, cly, 3, 3, 'k')
        c.ell(clx, cly, 2, 2, 'o')
        c.px(clx - side, cly - 1, 'y')
        if snap:
            for d in range(3):
                c.px(clx + side * (d - 1) * 0, cly - 3 + d, 'w2' if d < 2 else 'k')
                c.px(clx + side, cly - 3 + d, 'w2' if d < 1 else 'k')


def a_platform(c, f, N):
    c.rect(0, 0, 48, 48, 'n2')
    c.rect(0, 26, 48, 22, 'n3')
    for x in range(48):
        if x % 2:
            c.px(x, 26, 'n2')
    twinkle_stars(c, f, 10, 48, 24, 7, N)
    for i, (cy, sp) in enumerate(((6, 1), (14, 2))):  # clouds
        x0 = 48 - (f * 3 * sp // 2 + i * 30) % 72
        c.rect(x0, cy, 10, 3, 'dd'); c.rect(x0 + 2, cy - 2, 5, 2, 'dd')
    for x in range(48):  # hills
        hgt = 6 + round(3 * math.sin((x + f * 48 // N) * TAU / 48 * 2))
        c.rect(x, 38 - hgt, 1, hgt, 'mf')
    sh = (f * 2) % 8
    for x in range(-8, 56):
        c.px(x, 38, 'g')
        c.px(x, 39, 'gd')
    for y in range(40, 48):
        for x in range(48):
            bx = (x + sh + (4 if (y // 4) % 2 else 0)) % 8
            c.px(x, y, 'brd' if bx == 0 or y % 4 == 0 else 'br')
    ox = 48 - (f * 2) % 64  # crate obstacle, one per loop (N=32 -> 64 px)
    c.rect(ox, 31, 7, 7, 'k'); c.rect(ox + 1, 32, 5, 5, 'o'); c.line(ox + 1, 32, ox + 5, 36, 'od'); c.line(ox + 5, 32, ox + 1, 36, 'od')
    cw = [4, 3, 1, 3][(f // 2) % 4]
    c.rect(ox + 3 - cw // 2, 21, cw, 5, 'y')
    rx = 10
    d = ox - rx
    jump = 0
    if -10 < d < 14:
        p = (14 - d) / 24
        jump = round(13 * math.sin(math.pi * p))
    c.sprite(rx, 29 - jump - (f // 2) % 2 * (jump == 0), ROBOT + [ROBOT_FEET[(f // 2) % 2] if not jump else ROBOT_FEET[1]])
    if jump == 0 and f % 2 == 0:
        c.px(rx - 1, 37, 'l')


def a_cube(c, f, N):
    c.rect(0, 0, 48, 48, 'n0')
    for y in range(32, 48):  # floor grid
        if y in (33, 36, 40, 45):
            c.rect(0, y, 48, 1, 'n2')
    for i in range(-6, 7):
        c.line(24 + i * 3, 32, 24 + i * 9, 48, 'n2')
    a = TAU / 4 * f / N
    tx = .55
    V = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    P = []
    for x, y, z in V:
        x2 = x * math.cos(a) + z * math.sin(a); z2 = -x * math.sin(a) + z * math.cos(a)
        y2 = y * math.cos(tx) - z2 * math.sin(tx); z3 = y * math.sin(tx) + z2 * math.cos(tx)
        s = 11 / (1 + z3 * .18)
        P.append((24 + x2 * s, 22 + y2 * s, z3))
    E = [(i, j) for i in range(8) for j in range(i + 1, 8) if bin(i ^ j).count('1') == 1]
    c.ell(24, 40, 12, 2, 'n2')
    E.sort(key=lambda e: -(P[e[0]][2] + P[e[1]][2]))
    for i, j in E:
        back = P[i][2] + P[j][2] > .4
        c.line(P[i][0], P[i][1], P[j][0], P[j][1], 'p' if back else 'c')
    for x, y, z in P:
        c.px(x, y, 'o' if z < .2 else 'od')
    # orbiting pixel
    oa = TAU * f / N
    c.px(24 + 19 * math.cos(oa), 22 + 5 * math.sin(oa), 'y')


def a_globe(c, f, N):
    c.rect(0, 0, 48, 48, 'n0')
    twinkle_stars(c, f, 18, 48, 48, 3, N)
    rot = TAU * f / N
    R, CX, CY = 15, 24, 23
    sa = TAU * f / N
    sat = (CX + 21 * math.cos(sa), CY + 6 * math.sin(sa))
    for i in range(24):  # orbit ring (behind)
        t = TAU * i / 24
        if math.sin(t) < 0:
            c.px(CX + 21 * math.cos(t), CY + 6 * math.sin(t), 'n3')
    if math.sin(sa) < 0:
        c.rect(sat[0] - 1, sat[1] - 1, 3, 3, 'm'); c.px(sat[0], sat[1], 'y')
    for y in range(CY - R - 1, CY + R + 2):
        for x in range(CX - R - 1, CX + R + 2):
            nx, ny = (x - CX) / R, (y - CY) / R
            dd = nx * nx + ny * ny
            if dd > 1:
                if dd < 1.15:
                    c.px(x, y, 'k')
                continue
            nz = math.sqrt(1 - dd)
            lat = math.asin(-ny)
            lon = math.atan2(nx, nz) + rot
            v = math.sin(3 * lon) * math.cos(2 * lat) + .6 * math.sin(5 * lon + 1.3) * math.sin(3 * lat + .5) + .4 * math.cos(2 * lon - .7 + 4 * lat)
            light = -nx * .55 - ny * .45 + nz * .7
            if abs(lat) > 1.15:
                k = 'w' if light > .2 else 'l'
            elif v > .45:
                k = 'g' if light > .25 else 'gd'
            else:
                k = 'b' if light > .25 else 'bd'
            c.px(x, y, k)
    for i in range(24):
        t = TAU * i / 24
        if math.sin(t) >= 0:
            c.px(CX + 21 * math.cos(t), CY + 6 * math.sin(t), 'd')
    if math.sin(sa) >= 0:
        c.rect(sat[0] - 1, sat[1] - 1, 3, 3, 'm'); c.px(sat[0], sat[1], 'y')
        c.px(sat[0] - 2, sat[1], 'c'); c.px(sat[0] + 2, sat[1], 'c')


RAMP = ['bd', 'b', 'c', 't', 'g', 'y', 'o', 'pk', 'm', 'p']
FIRE = ['n2', 'p', 'm', 'pk', 'r', 'o', 'y', 'w', 'y', 'o', 'pk', 'm']


def plasma(c, x0, y0, w, h, f, N, ramp=RAMP, cell=1):
    T = TAU * f / N
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            v = (math.sin(x / 4 + T) + math.sin(y / 5 - T) + math.sin((x + y) / 7 + T)
                 + math.sin(math.hypot(x - w / 2, y - h / 2) / 4 - 2 * T))
            i = int((v + 4) / 8 * len(ramp) * 1.5 + f / N * len(ramp)) % len(ramp)
            c.rect(x0 + x, y0 + y, cell, cell, ramp[i])


def a_plasma(c, f, N):
    plasma(c, 0, 0, 48, 48, f, N, cell=2)
    # a tiny code window floating over it
    c.rect(8, 16, 32, 16, 'k')
    c.rect(9, 17, 30, 14, 'n0')
    c.text(11, 20, '</>', lambda n: ['pk', 'y', 'c'][n])
    if (f // 4) % 2:
        c.rect(30, 20, 2, 7, 'w')


def a_cradle(c, f, N):
    T = TAU * f / N
    c.rect(0, 0, 48, 48, 'n1')
    c.rect(0, 43, 48, 5, 'dd'); c.rect(0, 43, 48, 1, 'd')
    c.rect(5, 4, 38, 2, 'gr'); c.rect(5, 4, 38, 1, 'l')
    c.rect(5, 6, 2, 37, 'd'); c.rect(41, 6, 2, 37, 'd')
    th = .75 * math.sin(T)
    L = 26
    for i in range(5):
        px0 = 24 + (i - 2) * 7
        ang = min(th, 0) if i == 0 else max(th, 0) if i == 4 else 0
        bx, by = px0 + L * math.sin(ang), 6 + L * math.cos(ang)
        c.line(px0, 6, bx, by, 'gr')
        c.ell(bx, by, 3, 3, 'k')
        c.ell(bx, by, 2, 2, 'l')
        c.px(bx - 1, by - 1, 'w'); c.px(bx + 1, by + 1, 'gr')
        c.ell(bx, 42, 2, 0, 'n3')
    hit = f % (N // 2)
    if hit in (0, 1):
        sx = 24 - 7 * 1.5 if (f // (N // 2)) % 2 == 0 else 24 + 7 * 1.5
        for dx, dy in ((0, -4), (0, 4), (-1, -3), (1, 3)):
            c.px(sx + dx, 32 + dy, 'y')


def a_mosaic(c, f, N):
    c.rect(0, 0, 48, 48, 'n1')
    c.rect(2, 2, 44, 11, 'k'); c.rect(3, 3, 42, 9, 'dd')
    c.frame(5, 5, 4, 4, 'l'); c.px(9, 9, 'l'); c.px(10, 10, 'l')
    q = '*.RS'
    n = min(len(q), f // 3)
    c.text(13, 4, q[:n], 'w')
    if (f // 3) % 2 == 0 or n < len(q):
        c.rect(13 + n * 6, 4, 1, 7, 'c')
    kinds = 'rfdtrprcfrdtpr' + 'rf'
    cols = {'r': 'o', 't': 'b', 'p': 'y', 'c': 'pk'}
    shown = (f - 12) // 2 if f >= 12 else -1
    rank = 0
    for idx in range(16):
        cc, rr = idx % 4, idx // 4
        x, y = 4 + cc * 11, 16 + rr * 8
        kd = kinds[idx]
        match = kd == 'r'
        dim = f >= 12 and not match
        if kd in 'fd':
            fk, fs = ('d', 'dd') if dim else ('y', 'o')
            c.rect(x, y + 1, 3, 1, fk); c.rect(x, y + 2, 8, 5, fk); c.rect(x, y + 6, 8, 1, fs)
        else:
            pk_, bk = ('dd', 'd') if dim else ('l', cols[kd])
            c.rect(x + 1, y, 6, 7, pk_); c.px(x + 6, y, 'n1'); c.rect(x + 1, y + 4, 6, 2, bk)
        if match and f >= 12:
            if rank <= shown:
                c.frame(x - 1, y - 1, 10, 9, 'c' if rank == shown else 't')
            rank += 1


def a_forge(c, f, N):
    c.rect(0, 0, 48, 48, 'n1')
    p = (f % 16) / 16
    hit = f % 16 in (8, 9)
    c.ell(24, 30, 16 + hit * 2, 8 + hit, 'n2')
    c.rect(0, 44, 48, 4, 'k')
    c.rect(4, 30, 2, 1, 'd'); c.rect(6, 30, 4, 2, 'd')
    c.rect(10, 30, 28, 4, 'd'); c.rect(10, 30, 28, 1, 'gr')
    c.rect(18, 34, 12, 5, 'dd')
    c.rect(12, 39, 24, 5, 'd'); c.rect(12, 39, 24, 1, 'gr')
    heat = ['r', 'o', 'y', 'o'][(f // 2) % 4]
    c.rect(15, 27, 18, 3, 'w' if hit else heat)
    c.rect(16, 28, 16, 1, 'y' if not hit else 'w')
    raised = math.radians(70)
    if p < .5:
        ang = raised * (1 - (p / .5) ** 2)
    else:
        ang = raised * ((p - .5) / .5)
    PX, PY, L = 46, 23, 17
    hx, hy = PX - L * math.cos(ang), PY - L * math.sin(ang)
    c.line(PX, PY, hx, hy, 'br'); c.line(PX, PY + 1, hx, hy + 1, 'brd')
    c.rect(hx - 4, hy - 3, 8, 6, 'k'); c.rect(hx - 3, hy - 2, 6, 4, 'gr'); c.rect(hx - 3, hy - 2, 6, 1, 'l')
    for f0 in (8, 24):
        t = (f - f0) % N
        if t < 7:
            for i in range(12):
                vx = math.cos(i * 2.4) * (1.5 + (i % 3) * .6)
                vy = -abs(math.sin(i * 1.7)) * 2.6 - .4
                x, y = 25 + vx * t, 26 + vy * t + .35 * t * t
                c.px(x, y, ['w', 'y', 'y', 'o', 'o', 'r', 'r'][t])


def a_cpsat(c, f, N):
    c.rect(0, 0, 48, 48, 'n1')
    cols = ['o', 'b', 'g', 'y', 'pk', 'm']
    order = list(range(36))
    random.Random(5).shuffle(order)
    filled = min(36, f * 36 // 28)
    bad = order[filled] if 9 <= f <= 11 and filled < 36 else None
    solved = f >= 29
    for idx in range(36):
        r, cc = idx // 6, idx % 6
        x, y = 3 + cc * 7, 3 + r * 7
        pos = order.index(idx)
        if pos < filled:
            k = cols[(r * 2 + cc) % 6]
            c.rect(x, y, 6, 6, k); c.px(x, y, 'w')
            if pos == filled - 1 and not solved:
                c.frame(x - 1, y - 1, 8, 8, 'w')
        elif idx == bad:
            c.rect(x, y, 6, 6, 'r' if f % 2 else 'k'); c.text(x, y - 1, 'X'[:0], 'w')
        else:
            c.rect(x, y, 6, 6, 'dd')
    if solved:
        if (f // 2) % 2:
            c.frame(1, 1, 46, 46, 'g')
        c.sprite(18, 19, CHECK, sc=1)


def a_ui(c, f, N):
    T = TAU * f / N
    c.rect(0, 0, 48, 48, 'n2')
    for y in range(2, 48, 4):
        for x in range(2, 48, 4):
            c.px(x, y, 'n3')
    c.rect(3, 3, 42, 42, 'k')
    c.rect(4, 4, 40, 6, 'b'); c.rect(4, 4, 40, 1, 'c')
    c.rect(6, 6, 2, 2, 'w'); c.rect(9, 6, 8, 2, 'l')
    c.rect(39, 5, 3, 3, 'r')
    c.rect(4, 10, 40, 34, 'dd')
    k1 = 7 + round(31 * (.5 + .5 * math.sin(T)))
    k2 = 7 + round(31 * (.5 + .5 * math.sin(T * 2 + 1)))
    for y, kx, col in ((14, k1, 'p'), (20, k2, 't')):
        c.rect(7, y, 33, 3, 'n3'); c.rect(7, y, kx - 7, 3, col)
        c.rect(kx - 1, y - 1, 3, 5, 'c' if col == 'p' else 'w')
    on = (f // 8) % 2
    c.frame(7, 26, 5, 5, 'gr')
    if on:
        c.rect(8, 27, 3, 3, 'g')
    c.rect(14, 28, 18 if on else 12, 1, 'gr')
    for i in range(7):
        h = 2 + round(8 * (.5 + .5 * math.sin(T * (1 + i % 2) + i)))
        c.rect(7 + i * 5, 42 - h, 4, h, ['t', 'c', 'b', 'p', 'm', 'pk', 'o'][i])
    c.sprite(k1, 15, ARROW)


def a_nodes(c, f, N):
    c.rect(0, 0, 48, 48, 'n0')
    for y in range(1, 48, 4):
        for x in range(1, 48, 4):
            c.px(x, y, 'n2')

    def node(x, y, w, h, hk):
        c.rect(x, y, w, h, 'k'); c.rect(x + 1, y + 1, w - 2, 3, hk); c.rect(x + 1, y + 4, w - 2, h - 5, 'dd')

    node(1, 6, 16, 13, 'm'); node(1, 28, 16, 13, 't'); node(25, 6, 22, 36, 'o')
    for i in range(3):
        c.rect(3, 9 + i * 3 + 1, 8 + (i * 3) % 5, 1, 'gr'); c.rect(3, 31 + i * 3 + 1, 6 + (i * 2) % 5, 1, 'gr')
    plasma(c, 27, 12, 18, 18, f, N, FIRE)
    c.rect(27, 33, 18, 1, 'gr'); c.rect(27, 36, 12, 1, 'gr')

    def bez(a, b, t):
        (x0, y0), (x1, y1) = a, b
        mx = (x0 + x1) / 2
        u = 1 - t
        return (u ** 3 * x0 + 3 * u * u * t * mx + 3 * u * t * t * mx + t ** 3 * x1,
                u ** 3 * y0 + 3 * u * u * t * y0 + 3 * u * t * t * y1 + t ** 3 * y1)

    for (a, b, k) in (((17, 13), (25, 16), 'y'), ((17, 35), (25, 24), 'c')):
        for i in range(21):
            c.px(*bez(a, b, i / 20), 'd')
        for j in range(2):
            c.px(*bez(a, b, ((f / N) * 2 + j / 2) % 1), k)
        c.rect(a[0] - 1, a[1] - 1, 2, 3, k); c.rect(b[0], b[1] - 1, 2, 3, k)


def a_stack(c, f, N):
    c.rect(0, 0, 48, 48, 'n1')
    c.rect(0, 44, 48, 4, 'dd'); c.rect(0, 44, 48, 1, 'gr')
    boxes = [(7, 36), (19, 36), (31, 36), (13, 28), (25, 28), (19, 20)]
    cols = ['o', 'b', 'g', 'y', 'pk', 'm']
    for i, (bx, by) in enumerate(boxes):
        t = f - i * 4
        if t < 0 or f >= N - 2:
            continue
        if t < 4:
            y = -10 + (by + 10) * (t / 4) ** 2
        elif t == 4:
            y = by - 1
        else:
            y = by
        tilt = 1 if t == 3 else 0
        c.rect(bx, y, 10, 8, 'k'); c.rect(bx + 1, y + 1, 8, 6, cols[i]); c.rect(bx + 1, y + 1, 8, 1, 'w')
        c.px(bx + 8, y + 6, 'k') if tilt else None
        if t in (4, 5):
            for dx in (-2, 11):
                c.px(bx + dx, by + 7 - (t - 4), 'l')


def a_db(c, f, N):
    c.rect(0, 0, 48, 48, 'n1')
    # database cylinder
    c.ell(9, 7, 6, 2, 'k'); c.rect(3, 7, 13, 12, 'k'); c.ell(9, 19, 6, 2, 'k')
    c.ell(9, 18, 5, 2, 'bd'); c.rect(4, 7, 11, 11, 'b'); c.ell(9, 7, 5, 1, 'c')
    for y in (11, 15):
        c.rect(4, y, 11, 1, 'bd')
    c.px(13, 9, 'w')
    # one html file
    c.rect(22, 3, 22, 16, 'k'); c.rect(23, 4, 20, 14, 'l'); c.rect(23, 4, 20, 3, 'r')
    c.text(24, 9, '<>', 'n1')
    c.rect(37, 10, 4, 1, 'gr'); c.rect(37, 13, 4, 1, 'gr')
    c.line(16, 12, 21, 12, 'y' if (f // 2) % 2 else 'o')
    # table, the selected row walks down
    c.rect(2, 23, 44, 23, 'k')
    c.rect(3, 24, 42, 4, 'p')
    for x in (16, 30):
        c.rect(x, 24, 1, 21, 'k')
    sel = (f // 4) % 4
    for r in range(4):
        y = 29 + r * 4
        c.rect(3, y, 42, 3, 'n3' if r != sel else 'b')
        for col, x0 in enumerate((4, 18, 32)):
            ln = 4 + (hsh(r, col, f // 16) % 7)
            c.rect(x0, y + 1, min(ln, 11), 1, 'w' if r == sel else 'gr')


def a_movie(c, f, N):
    c.rect(0, 0, 48, 48, 'n1')
    c.rect(0, 8, 48, 32, 'k')
    sh = (f * 2) % 16
    for x in range(-16, 64, 4):  # sprocket holes
        c.rect(x - sh % 4 + 1, 10, 2, 2, 'gr'); c.rect(x - sh % 4 + 1, 36, 2, 2, 'gr')
    for i in range(-1, 4):  # frames of a little scene scroll by
        x0 = i * 16 - sh + 2
        c.rect(x0, 14, 13, 20, 'w2')
        c.rect(x0, 29, 13, 5, 'gd'); c.rect(x0, 29, 13, 1, 'g')
        k = i + f // 8
        bx = x0 + 2 + (k * 3) % 9
        by = 28 - abs(4 - (k * 2) % 9)
        c.ell(bx, by - 1, 1, 1, 'y')
    # play button
    if (f // 8) % 2 == 0:
        for j in range(9):
            c.rect(21, 20 + j, 1 + min(j, 8 - j), 1, 'w')
    c.rect(0, 42, 48, 2, 'dd'); c.rect(0, 42, (f * 48) // N, 2, 'pk')


# ------------------------------------------------------------ tiles and cards

def tile(name, label, fn, N=32):
    frames = []
    for f in range(N):
        c = Cv(52, 62, 'k')
        c.frame(0, 0, 52, 62, 'n3')
        c.frame(1, 1, 50, 60, 'k')
        c.at(2, 2, 48, 48)
        fn(c, f, N)
        c.reset()
        c.rect(2, 50, 48, 10, 'n1')
        c.text(2 + (48 - tw(label)) // 2, 52, label, 'l')
        frames.append(c)
    save(name, frames, scale=3)


def card(name, title, sub, lang, lk, fn, N=32):
    frames = []
    for f in range(N):
        c = Cv(184, 56, 'n1')
        c.frame(0, 0, 184, 56, 'n3')
        c.rect(1, 1, 182, 1, 'n2')
        c.at(4, 4, 48, 48)
        fn(c, f, N)
        c.reset()
        c.frame(3, 3, 50, 50, 'k')
        c.text(58, 7, title, 'w', shadow='k')
        c.rect(58, 17, tw(title), 1, lk)
        c.text(58, 23, sub, 'gr')
        c.rect(58, 40, 5, 5, lk)
        c.text(66, 39, lang, 'l')
        if (f // 4) % 2:
            c.text(170, 39, '>', 'y')
        frames.append(c)
    save(name, frames, scale=3)


# ------------------------------------------------------------ banners

def header():
    N = 48
    W, H = 240, 64
    rnd = random.Random(11)
    stars = [(rnd.randrange(W), rnd.randrange(44), rnd.random(), rnd.random() < .15) for _ in range(55)]
    frames = []
    for f in range(N):
        c = Cv(W, H, 'n0')
        bands = [(0, 'n0'), (18, 'n1'), (32, 'n2'), (44, 'n3')]
        for (y0, k0), (y1, _) in zip(bands, bands[1:] + [(H, None)]):
            c.rect(0, y0, W, y1 - y0, k0)
            if y0:
                prev = bands[bands.index((y0, k0)) - 1][1]
                for x in range(W):
                    if x % 2 == 0:
                        c.px(x, y0, prev)
                    if x % 4 == 0:
                        c.px(x, y0 + 1, prev)
        for x, y, ph, big in stars:
            v = (math.sin(TAU * (f / N * 2 + ph)) + 1) / 2
            k = 'w' if v > .75 else 'l' if v > .4 else 'gr' if v > .15 else None
            if k:
                c.px(x, y, k)
                if big and v > .6:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        c.px(x + dx, y + dy, 'gr')
        c.ell(214, 13, 7, 7, 'l'); c.ell(212, 11, 5, 5, 'w')
        for dx, dy in ((3, 2), (-2, 4), (1, -3), (4, -1)):
            c.px(214 + dx, 13 + dy, 'gr')
        c.ell(217, 15, 1, 1, 'gr')
        if 6 <= f < 16:  # shooting star
            t = f - 6
            sx, sy = 170 - t * 6, 3 + t * 3
            for k in range(6):
                c.px(sx + k * 2, sy - k, ['w', 'w', 'l', 'l', 'gr', 'd'][k])
                c.px(sx + k * 2 + 1, sy - k, ['w', 'l', 'l', 'gr', 'd', 'd'][k])
        for x in range(W):
            h1 = 14 + 6 * math.sin(x * .045 + 1) + 4 * math.sin(x * .11) + 2 * math.sin(x * .27)
            c.rect(x, 56 - int(h1), 1, int(h1), 'mf')
        for x in range(W):
            h2 = 6 + 3 * math.sin(x * .07 + 2) + 2 * math.sin(x * .19 + .5)
            c.rect(x, 56 - int(h2), 1, int(h2), 'mn')
        sh = (f * 2) % 8
        c.rect(0, 56, W, 1, 'g'); c.rect(0, 57, W, 1, 'gd')
        for y in range(58, H):
            for x in range(W):
                bx = (x + sh + (4 if (y // 3) % 2 else 0)) % 8
                c.px(x, y, 'brd' if bx == 0 or y % 3 == 0 else 'br')
        for x in range(W):
            if (x + sh) % 8 == 3:
                c.px(x, 55, 'gd')
        title = 'TOIKRON'
        tx = (W - tw(title, 3)) // 2
        shine = -40 + f * (tw(title, 3) + 80) / N  # a glint sweeps across the gold letters
        for i, ch in enumerate(title):
            dy = round(2 * math.sin(TAU * f / N * 2 - i * .8))
            gx, gy = tx + i * 18, 9 + dy
            c.text(gx + 3, gy + 3, ch, 'k', 3)
            for j, row in enumerate(FONT[ch]):
                for b, bit in enumerate(row):
                    if bit != '#':
                        continue
                    for u in range(3):
                        for v in range(3):
                            x, y = gx + b * 3 + u, gy + j * 3 + v
                            d = (x - tx) - shine + (y - 9) * .6
                            k = 'yd' if j >= 5 else 'y'
                            if j == 0 and v == 0:
                                k = 'yl'
                            if -3 <= d <= 3:
                                k = 'w' if abs(d) <= 1 else 'yl'
                            c.px(x, y, k)
        sub = 'GAME CHANGER DEVELOPMENT'
        sx = (W - tw(sub)) // 2
        c.text(sx, 36, sub, 'l')
        if (f // 6) % 2 == 0:
            c.rect(sx + tw(sub) + 2, 36, 5, 7, 'c')
        # bugs scroll in; the mouse hops over each one
        MX = 30
        jump = 0
        for kb in range(3):
            bx = (W + 10) - ((f * 2 + kb * 96) % 288) + 10
            c.sprite(bx, 51, BUG + [BUG_LEGS[(f // 2) % 2]])
            d = bx - MX
            if -12 < d < 16:
                jump = max(jump, round(14 * math.sin(math.pi * (16 - d) / 28)))
        draw_mouse(c, MX, 41 - jump, f, blink=(f % 24) in (20, 21), run=jump == 0)
        if jump == 0 and f % 3 == 0:
            c.px(MX - 2, 55, 'l'); c.px(MX - 4, 54, 'gr')
        frames.append(c)
    save('header.gif', frames, ms=80, scale=4)


def divider():
    N = 60
    W, H = 240, 20
    frames = []
    for f in range(N):
        c = Cv(W, H, 'n0')
        for x in range(W):
            if (x + f * 2) % 6 < 3:
                c.px(x, 17, 'n3')
        mx = -20 + f * (W + 40) / N
        for k in range(1, 9):
            tx = mx - k * 7
            col = ['y', 'o', 'yd'][(k + f) % 3]
            c.px(tx, 10 + round(2 * math.sin(k + f * .7)), col)
            if k % 2 == 0:
                c.px(tx + 1, 9 + round(2 * math.sin(k + f * .7)), 'w')
        draw_mouse(c, mx, 2 - (f // 3) % 2, f, cable=True)
        frames.append(c)
    save('divider.gif', frames, ms=60, scale=4)


def heading(name, txt, icon_k, fire=False):
    N = 32
    W, H = 240, 22
    frames = []
    rain = ['pk', 'o', 'y', 'g', 'c', 'm']
    for f in range(N):
        c = Cv(W, H, 'n0')
        x0 = (W - tw(txt, 2)) // 2
        c.text(x0 + 2, 5, txt, 'k', 2)
        c.text(x0, 3, txt, lambda n: icon_k if txt[n] in '*><' else 'w', 2)
        if fire:
            draw_fire(c, x0 - 18, 3, f, 2)
            draw_fire(c, x0 + tw(txt, 2) + 8, 3, f + 3, 2)
        for i in range(W):
            if (i - f * 2) % 16 < 8:
                c.px(i, H - 2, 'n3')
        rnd = random.Random(len(txt))
        for i in range(10):
            spans = [r for r in ((4, x0 - 22), (x0 + tw(txt, 2) + 22, W - 4)) if r[1] > r[0]]
            if not spans:
                break
            sx = rnd.randrange(*rnd.choice(spans))
            sy = rnd.randrange(3, H - 4)
            if (f // 2 + i * 3) % 8 < 3:
                c.px(sx, sy, 'w')
                if (f // 2 + i * 3) % 8 == 1:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        c.px(sx + dx, sy + dy, icon_k)
        frames.append(c)
    save(name, frames, ms=80, scale=4)


def stats():
    N = 48
    W, H = 240, 84
    rows = [('RUST', 12, 'o'), ('HTML/JS', 9, 'r'), ('C++', 8, 'pk'), ('TYPESCRIPT', 7, 'b')]
    frames = []
    for f in range(N):
        c = Cv(W, H, 'n1')
        c.frame(0, 0, W, H, 'n3'); c.frame(2, 2, W - 4, H - 4, 'n2')
        c.rect(7, 13, 62, 44, 'k'); c.rect(8, 14, 60, 42, 'n0')
        twinkle_stars(c, f, 8, 42, 20, 9, N) if False else None
        for i in range(5):
            sx, sy = 10 + (i * 17) % 52, 16 + (i * 11) % 14
            if (f // 4 + i) % 5 < 2:
                c.px(sx, sy, 'l')
        c.rect(8, 50, 60, 6, 'gd'); c.rect(8, 50, 60, 1, 'g')
        bob = (f // 6) % 2
        draw_mouse(c, 24, 22 - bob, f, sc=2, blink=(f % 24) in (20, 21), run=False, cable=False)
        c.text(9, 66, 'LV 99', 'y')
        draw_fire(c, 40, 66, f)
        c.text(76, 9, 'TOIKRON', 'w', 2, shadow='k')
        for i in range(5):
            beat = (f // 4 + i) % 12 == 0
            draw_fire(c, 166 + i * 8, 12, f + i * 2)
        for r, (lab, v, k) in enumerate(rows):
            y = 32 + r * 11
            c.text(76, y, lab, 'l')
            shown = min(v, f * 12 // 14)
            for s in range(12):
                x = 138 + s * 8
                if s < shown:
                    c.rect(x, y + 1, 7, 5, k)
                    c.rect(x, y + 1, 7, 1, 'w' if (f - 14 - s) % 24 in (0, 1) and f > 14 else k)
                else:
                    c.rect(x, y + 1, 7, 5, 'dd')
        frames.append(c)
    save('stats.gif', frames, ms=80, scale=4)


def footer():
    N = 40
    W, H = 240, 44
    frames = []
    for f in range(N):
        c = Cv(W, H, 'n0')
        c.rect(0, 20, W, 16, 'n1')
        for x in range(W):
            if x % 2:
                c.px(x, 20, 'n0')
        twinkle_stars(c, f, 30, W, 20, 21, N)
        for x in range(W):
            h = 5 + 3 * math.sin(x * .09) + 2 * math.sin(x * .23 + 1)
            c.rect(x, 36 - int(h), 1, int(h), 'mn')
        c.rect(0, 36, W, 8, 'gd'); c.rect(0, 36, W, 1, 'g')
        for x in range(W):
            for y in range(37, H):
                if hsh(x, y) % 11 == 0:
                    c.px(x, y, 'mn')
        fx = 150
        glow = 18 + (f % 4 == 0)
        c.ell(fx, 37, glow, 2, 'n3') if False else None
        c.line(fx - 6, 36, fx + 5, 33, 'brd'); c.line(fx - 5, 33, fx + 6, 36, 'br')
        for i in range(-4, 5):
            h = 4 + round(3 * abs(math.sin(f * .9 + i * 1.3))) + (4 - abs(i))
            for j in range(h):
                k = 'w' if j < 2 and abs(i) < 2 else 'y' if j < h * .45 else 'o' if j < h * .75 else 'r'
                c.px(fx + i, 33 - j, k)
        for i in range(4):
            t = (f + i * 10) % N
            c.px(fx + round(3 * math.sin(t * .5 + i)), 24 - t // 2, 'o' if t < 12 else 'r' if t < 22 else None) if t < 26 else None
        draw_mouse(c, 118, 22, f, run=False, cable=True, blink=True)
        for i in range(3):
            t = (f + i * 13) % N
            c.text(130 + t // 3 + i, 18 - t // 2, 'Z', 'l' if t < 25 else 'gr') if t < 34 else None
        msg = 'THANKS FOR VISITING'
        c.text((W - tw(msg)) // 2 - 40, 6, msg, 'l') if False else None
        c.text(14, 8, msg, 'l')
        draw_fire(c, 14 + tw(msg) + 4, 8, f)
        frames.append(c)
    save('footer.gif', frames, ms=90, scale=4)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    header()
    divider()
    heading('h-interests.gif', "I'M INTERESTED IN", 'o', fire=True)
    heading('h-quests.gif', '> QUEST LOG <', 'y')
    heading('h-stats.gif', '* PLAYER STATS *', 'c')
    stats()
    tile('t-rust.gif', 'RUST', a_crab)
    tile('t-gamedev.gif', 'GAMEDEV', a_platform)
    tile('t-3d.gif', '3D', a_cube)
    tile('t-wasm.gif', 'WASM', a_globe)
    tile('t-shaders.gif', 'SHADERS', a_plasma)
    tile('t-physics.gif', 'PHYSICS', a_cradle)
    tile('t-cpsat.gif', 'CP-SAT', a_cpsat, N=40)
    tile('t-blender.gif', 'BLENDER', a_nodes)
    card('c-mosaic.gif', 'MOSAIC-EXPLORER', 'NTFS SEARCH  NSH UI', 'RUST', 'o', a_mosaic)
    card('c-forge.gif', 'FORGE', 'RUST CODEGEN BACKEND', 'RUST', 'o', a_forge)
    card('c-imdesign.gif', 'IMDESIGNMANAGER', 'IMGUI UI BUILDER', 'C++', 'pk', a_ui)
    card('c-dbviz.gif', 'DBVISUALIZER', 'SQLITE IN ONE HTML', 'HTML', 'r', a_db)
    card('c-site.gif', 'TOIKRON.GITHUB.IO', 'CP-SAT BENCHMARKS', 'HTML', 'r', a_cpsat, N=40)
    card('c-movie.gif', 'BEVY_MOVIE_PLAYER', 'VIDEO IN BEVY', 'RUST', 'o', a_movie)
    footer()
