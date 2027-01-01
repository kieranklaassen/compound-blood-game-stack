"""The map of the whole land for the button "Kaart": painted from the numbers in game/wild_plan.blood, wild.blood and world.blood.
    python art/map.py       assets/ui/land.webp, 960 m by 600 m, north above
"""
import math, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.join(HERE, '..', 'game')
SRC = '\n'.join(open(os.path.join(GAME, f)).read() for f in ('wild_plan.blood', 'wild.blood', 'world.blood'))
def table(name):
    m = re.search(r'const ' + name + r':[^=]*= \[(.*?)\]\n', SRC, re.S)
    return [tuple(float(v) for v in re.findall(r'-?\d+\.?\d*', t)) for t in re.findall(r'\(([^)]*)\)', m[1])]
X0, Z0, WIDE, HIGH, K = -780.0, -300.0, 960, 600, 3
X, Z = np.meshgrid(X0 + (np.arange(WIDE * 2) + 0.5) / 2, Z0 + (np.arange(HIGH * 2) + 0.5) / 2)
soft = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def lines(path, ax=X, az=Z):
    d = np.full(ax.shape, 999.0)
    for a, b in zip(path, path[1:]):
        dx, dz = b[0] - a[0], b[1] - a[1]; q = dx * dx + dz * dz
        if q == 0: continue
        t = np.clip(((ax - a[0]) * dx + (az - a[1]) * dz) / q, 0, 1); d = np.minimum(d, np.hypot(ax - a[0] - dx * t, az - a[1] - dz * t))
    return d
rgb = lambda h: np.array([h >> 16, h >> 8 & 255, h & 255], float)
wave = 9 * np.sin(X * .041) * np.cos(Z * .053)
hill = np.zeros(X.shape)
for x, z, r, h in table('WILD_PEAKS'):
    u = np.clip(1 - np.hypot(X - x, Z - z) / r, 0, 1); a = np.arctan2(Z - z, X - x)
    hill = np.maximum(hill, h * u * u * (2.1 - 1.1 * u) * (1 + .2 * np.sin(a * 5 + x) * (1 - u) + .1 * np.sin(a * 9 + z + u * 4)))
img = np.zeros(X.shape + (3,)); img[:] = rgb(0xA9CF6B)
def put(mask, color): img[mask] = rgb(color)
wild = X < -180
east = X < -194 + 9 * np.sin(Z * .045) + 5 * np.sin(Z * .11)
west = -466 + 11 * np.sin(Z * .05) + 6 * np.sin(Z * .13 + 1)
put(east & (X > west) & (Z > 88 + wave), 0xC48CC0)
put(east & (X > west) & (Z < -36 + wave), 0x6FA550)
put(wild & (np.hypot(X + 374, (Z - 133) * 1.14) < 38.7 + wave * .4), 0xF0DDA6)
put(X < -706 + wave * .4, 0xF0DDA6)
put(wild & (Z < -40) & (hill > 8.5 + wave * .3), 0xA9A297); put(wild & (hill > 27 + wave * .5), 0xF7F9FC)
for i, (a, b, c, d) in enumerate(table('WILD_BEDS')):
    for n in range(int((c - a) // 5)): put((X > a + n * 5) & (X < a + n * 5 + 4) & (Z > b) & (Z < d), (0xE8483C, 0xFFD23C, 0xF07AB0, 0x9A62D0, 0xFF9A3C)[(n + i) % 5])
for x, z, hx, hz, turn, _ in table('WORLD_FIELDS'):
    c, s = math.cos(turn), math.sin(turn); u, v = (X - x) * c - (Z - z) * s, (X - x) * s + (Z - z) * c
    put((abs(u) < hx) & (abs(v) < hz), 0xE8CC6A); put((abs(u) < hx) & (abs(v) < hz) & (u % 6 < 1.6), 0xD2B250)
put((X > 40) & (Z > -122) & (Z < 106), 0xD9D6CC)
for _ in range(1): img = np.stack([np.asarray(Image.fromarray(img[..., k].astype('uint8')).filter(ImageFilter.GaussianBlur(1.4)), float) for k in range(3)], -1)
# light from the north-west on the mountains
gz, gx = np.gradient(hill); light = np.clip(1 + (gx + gz) * .55, .72, 1.18); img *= light[..., None]
shore = -733 + 7 * np.sin(Z * .028) + 4 * np.sin(Z * .071 + 1)
lake = np.hypot((X - 107) / 50, (Z - 140) / 26) < 1
sea = X < shore - 3
river = lines(table('WILD_RIVER')) < 7.5; brook = lines(table('WORLD_BROOK')) < 3.6
water = sea | lake | (river & wild) | (brook & ~wild)
edge = np.asarray(Image.fromarray((water * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(5)), float) / 255
put(water, 0x5DB4E4); img[water] = (img * .0 + rgb(0x5DB4E4) * (1.12 - .22 * edge[..., None]))[water]
put((edge > .30) & ~water, 0xE7E0B8)
im = Image.fromarray(np.clip(img, 0, 255).astype('uint8')).resize((WIDE * K, HIGH * K), Image.LANCZOS); d = ImageDraw.Draw(im)
at = lambda x, z: ((x - X0) * K, (z - Z0) * K)
def road(path, wide, color, line):
    q = [at(p[0], p[1]) for p in path]
    for w, c in ((wide + 5, line), (wide, color)):
        d.line(q, fill=c, width=int(w), joint='curve')
        for x, y in (q[0], q[-1]): d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=c)
# trees: round ones and firs, in the woods and where the game has them
import random; dice = random.Random(4)
def tree(x, z, kind, s=1.0):
    X_, Y_ = at(x, z)
    if kind: d.polygon([(X_, Y_ - 15 * s), (X_ - 8 * s, Y_ + 5 * s), (X_ + 8 * s, Y_ + 5 * s)], fill='#2F6B3A', outline='#1F4A2A')
    else: d.ellipse([X_ - 8 * s, Y_ - 11 * s, X_ + 8 * s, Y_ + 5 * s], fill='#4B8F3C', outline='#2C5F28')
ring = [table('WILD_' + n) for n in ('RING', 'GATE', 'LONG', 'WOODS', 'MOOR')]
allp = np.array([p[:2] for r in ring for p in r] + [p[:2] for p in table('WILD_PLACES')] + [p[:2] for p in table('WILD_PLACES')])
spots = []
for _ in range(2600):
    x, z = dice.uniform(-735, -186), dice.uniform(-292, 292); i, j = int((z - Z0) * 2), int((x - X0) * 2)
    if water[i, j] or edge[i, j] > .1 or hill[i, j] > 16 or np.min(np.hypot(allp[:, 0] - x, allp[:, 1] - z)) < 10: continue
    c = im.getpixel((int(at(x, z)[0]), int(at(x, z)[1])))
    woods = x > -462 and z < -36; often = .62 if woods else .5 if z < -40 else .05
    if dice.random() < often and np.min(np.hypot(np.array([p[0] for p in table('WILD_PLACES')]) - x, np.array([p[1] for p in table('WILD_PLACES')]) - z)) > 19: spots.append((z, x, dice.random() < (.7 if woods or z < -40 else .3)))
for x, z, kind, s in table('WORLD_TREES'): spots.append((z, x, kind == 1))
for p in ring[2:]: road(p, 7, '#E3C48C', '#9A7A48')
for n in ('NORTH', 'INNER', 'FORD'): road(table('WORLD_' + n), 6, '#E3C48C', '#9A7A48')
for z, x, kind in sorted(spots): tree(x, z, kind)
for p in ring[:2] + [table('WORLD_MAIN')]: road(p, 11, '#FFFFFF', '#6A6F74')
xs, zs = (44, 84, 124, 164), (-118, -74, -30, 14, 58, 102)
for x in xs: road([(x, -118), (x, 102)], 10, '#FFFFFF', '#6A6F74')
for z in zs: road([(44, z), (164, z)], 10, '#FFFFFF', '#6A6F74')
for x in xs: road([(x, -118), (x, 102)], 10, '#FFFFFF', '#FFFFFF')
road([(0, -30), (0, -8)], 11, '#FFFFFF', '#6A6F74')
# houses in the blocks of the town
for a, b in zip(xs, xs[1:]):
    for c, e in zip(zs, zs[1:]):
        for k in range(6):
            x, z = a + 9 + (k % 3) * 11, c + 11 + (k // 3) * 20; q = at(x, z); w = dice.choice((11, 13, 15)); col = dice.choice(('#C8553D', '#B8442E', '#8C6A55', '#7A8894'))
            d.rectangle([q[0] - w, q[1] - 11, q[0] + w, q[1] + 11], fill=col, outline='#4A2E26', width=2); d.line([q[0] - w, q[1], q[0] + w, q[1]], fill='#4A2E26', width=2)
# farm and workshop
for x, z, w, h, col in ((-86, -3, 26, 17, '#A8402E'), (-86, 9, 9, 9, '#C9CED2'), (0, 2, 26, 22, '#C8352B')):
    q = at(x, z); d.rectangle([q[0] - w, q[1] - h, q[0] + w, q[1] + h], fill=col, outline='#3A2622', width=3)
im = im.resize((1440, 900), Image.LANCZOS)
im.save(os.path.join(HERE, '..', 'assets', 'ui', 'land.webp'), 'WEBP', quality=80, method=6)
print(os.path.getsize(os.path.join(HERE, '..', 'assets', 'ui', 'land.webp')), 'bytes')
