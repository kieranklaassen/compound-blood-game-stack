"""The tractor: 150 horses, no maker's name. Run: python art/tractor.py [part ...], with `pip install bpy` (Python 3.13).
Rear axle at y = 0, front axle at y = 2.78. The origin is on the ground below the rear axle."""
import math
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop import *

BASE = 2.78


def hoop(y, half, low, top, round_=.16, n=9, belly=0.0):
    """A cross-section of the bonnet at y: up one side, over the top, down the other."""
    row = [(-half - belly * .3, y, low), (-half - belly, y, low + (top - low) * .45)]
    for k in range(n):
        t = math.pi / 2 * k / (n - 1)
        row.append((-half + round_ * (1 - math.cos(t)), y, top - round_ + round_ * math.sin(t)))
    crown = [(-half * .33, y, top + .012), (0, y, top + .016)]
    row += crown
    return row + [(-x, y_, z) for x, y_, z in reversed(row[:-1])]


def arch(radius, a0, a1, x0, x1, stuff, thick=.03, lip=.05, n=26, y=0.0, z=0.0, square=0.0):
    """A mudguard round a wheel: angles from ahead (0) over the top (90) to behind (180)."""
    rows = []
    for k in range(n):
        t = math.radians(a0 + (a1 - a0) * k / (n - 1))
        c, s = math.cos(t), math.sin(t)
        r = radius * (1 + square * (abs(math.sin(2 * t)) ** 2))
        def at(x, d):
            return (x, y + c * (r + d), z + s * (r + d))
        rows.append([at(x0, -lip), at(x0, -.012), at(x0 + .03, .0), at((x0 + x1) / 2, .012), at(x1 - .06, .004), at(x1 - .015, -.014), at(x1, -.045), at(x1, -lip * 1.4)])
    return skin(rows, stuff, thick * .5, angle=50)


def paint():
    fresh()
    # bonnet: one pressing from the windscreen to the nose, falling towards the front
    spots = [(1.36, .405, 1.32, 2.02), (1.60, .405, 1.31, 2.005), (2.1, .40, 1.27, 1.955), (2.7, .39, 1.22, 1.87), (3.15, .375, 1.18, 1.775), (3.38, .36, 1.16, 1.70), (3.50, .335, 1.16, 1.635), (3.56, .30, 1.18, 1.56)]
    skin([hoop(y, w, lo, hi, .17 if y < 3.4 else .19, belly=.014) for y, w, lo, hi in spots], 'paint', .012, angle=60)
    # a raised spine down the middle
    skin([[(-w, y, z - .004), (-w * .72, y, z + .02), (0, y, z + .026), (w * .72, y, z + .02), (w, y, z - .004)] for y, w, z in
          [(1.40, .20, 2.034), (2.1, .185, 1.972), (2.7, .165, 1.888), (3.0, .15, 1.822), (3.14, .12, 1.784)]], 'paint', angle=60)
    # the rim round the grille
    for x in (-1, 1):
        box((x * .30, 3.53, 1.32), (.07, .10, .36), 'paint', .025, 3)
    box((0, 3.545, 1.565), (.56, .09, .09), 'paint', .035, 3)
    box((0, 3.52, 1.14), (.64, .13, .10), 'paint', .035, 3)
    # rear mudguards, wide, with a flat inner wall up to the cab
    both(arch(1.12, 18, 158, .72, 1.30, 'paint', .035, .06, 30, 0, .97, square=-.045))
    wall = [(math.cos(math.radians(a)) * 1.10, .97 + math.sin(math.radians(a)) * 1.10 * (1 - .045 * math.sin(2 * math.radians(a)) ** 2)) for a in range(18, 159, 7)]
    inner = [(y * .60, .97 + (z - .97) * .60) for y, z in reversed(wall)]
    both(plate(wall + inner, .715, .745, 'paint', .006))
    # front mudguards
    both(arch(.83, 22, 150, .70, 1.17, 'paint', .024, .05, 20, BASE, .73))
    # roof: a flat, rounded cap that hangs over the front
    rows = []
    for z, grow in ((2.90, -.035), (2.915, 0), (2.98, .012), (3.04, 0), (3.075, -.05), (3.095, -.16), (3.10, -.36)):
        row = []
        for k in range(44):
            t = TAU * k / 44
            c, s = math.cos(t), math.sin(t)
            p = 5.0
            r = (abs(c) ** p + abs(s) ** p) ** (-1 / p)
            row.append((c * r * (.80 + grow), .36 + s * r * (1.02 + grow), z - .03 * max(0, s) ** 2))
        rows.append(row)
    skin(rows, 'paint', closed=True, caps=True, angle=45)
    # steps' cover and the tool box
    both(box((.60, 1.42, 1.20), (.20, .30, .16), 'paint', .03, 3))
    save('tractor_paint', 1024)


def wheel_bits():
    both(rod((.30, 0, .97), (.70, 0, .97), .19, 'cast', 20, .02, .15))
    both(rod((.68, 0, .97), (.80, 0, .97), .24, 'cast', 24, .02))
    both(rod((.80, 0, .97), (.92, 0, .97), .10, 'worn', 18, .01))


def frame():
    fresh()
    # the iron spine: gearbox, engine, front bolster
    box((0, -.05, .98), (.56, .74, .62), 'cast', .05, 3)
    box((0, .62, .92), (.50, .72, .50), 'cast', .05, 3)
    box((0, 1.12, .92), (.62, .10, .58), 'cast', .02)
    box((0, 1.85, .98), (.46, 1.40, .46), 'cast', .04, 3)
    box((0, 1.85, .73), (.36, 1.26, .12), 'black', .03, 3)
    box((0, 1.86, 1.27), (.36, 1.30, .16), 'cast', .03)
    for k in range(6):
        y = 1.36 + k * .2
        both(rod((.20, y, 1.22), (.31, y, 1.28), .038, 'cast', 12, .006))
        both(rod((.22, y + .08, 1.02), (.25, y + .08, 1.02), .035, 'worn', 6, .004))
    box((0, 3.02, .86), (.50, .96, .30), 'cast', .05, 3)
    # weights hanging at the nose
    for k in range(8):
        x = -.301 + k * .086
        plate([(3.52, .66), (3.78, .62), (3.86, .70), (3.86, .96), (3.78, 1.04), (3.52, 1.04)], x - .037, x + .037, 'cast', .012)
    box((0, 3.52, .90), (.74, .10, .16), 'cast', .02)
    # filters, alternator, fan belt, pipes on the engine
    both(rod((.34, 2.20, .80), (.34, 2.20, 1.06), .06, 'yellow', 18, .012))
    both(rod((.30, 2.46, 1.06), (.44, 2.46, 1.06), .075, 'steel', 18, .01))
    both(pipe([(.24, 1.4, 1.1), (.36, 1.5, 1.12), (.36, 2.0, 1.16), (.36, 2.5, 1.10), (.24, 2.7, 1.0)], .016, 'black'))
    both(pipe([(.26, .5, 1.05), (.34, .7, .98), (.36, 1.2, .74), (.30, 1.9, .70), (.24, 2.6, .76)], .018, 'worn'))
    # exhaust at the right pillar of the cab
    pipe([(.24, 1.85, 1.26), (.46, 1.80, 1.30), (.60, 1.60, 1.34), (.60, 1.52, 1.6)], .05, 'worn', 14)
    rod((.60, 1.52, 1.50), (.60, 1.52, 2.44), .088, 'black', 24, .016)
    for z in (1.60, 1.98, 2.34):
        rod((.60, 1.52, z), (.60, 1.52, z + .03), .096, 'steel', 24, .006)
    for k in range(4):                        # slots in the shield
        for t in range(9):
            a = TAU * t / 18 - .2
            c = (.60 + math.cos(a) * .087, 1.52 + math.sin(a) * .087, 1.70 + k * .16)
            box(c, (.012, .012, .10), 'steel', .004, 1)
    pipe([(.60, 1.52, 2.42), (.60, 1.52, 2.82), (.60, 1.50, 2.96), (.62, 1.38, 3.05)], .044, 'chrome', 16)
    # air intake at the left pillar
    rod((-.60, 1.52, 1.34), (-.60, 1.52, 2.30), .055, 'black', 18, .01)
    rod((-.60, 1.52, 2.30), (-.60, 1.52, 2.46), .10, 'black', 22, .03)
    # grille, slats and lamps
    box((0, 3.50, 1.34), (.56, .05, .40), 'black', .01)
    for k in range(9):
        box((0, 3.535, 1.205 + k * .034), (.50, .03, .010), 'cast', .004, 1)
    both(box((.185, 3.560, 1.47), (.15, .05, .085), 'black', .02, 3))
    both(rod((.150, 3.575, 1.47), (.150, 3.594, 1.47), .031, 'lens', 20, .006))
    both(rod((.222, 3.575, 1.47), (.222, 3.594, 1.47), .031, 'lens', 20, .006))
    # vents in the side of the bonnet
    both(box((.412, 2.72, 1.50), (.018, .62, .26), 'black', .008))
    for k in range(7):
        both(box((.424, 2.72, 1.40 + k * .034), (.02, .58, .010), 'cast', .004, 1))
    both(box((.418, 1.84, 1.42), (.02, .56, .09), 'black', .008))
    # front axle: beam, hubs, steering, universal shaft
    box((0, BASE, .70), (1.10, .20, .18), 'cast', .05, 3)
    rod((0, BASE - .22, .72), (0, BASE + .22, .72), .15, 'cast', 20, .02)
    both(rod((.52, BASE, .71), (.70, BASE, .73), .11, 'cast', 18, .015, .15))
    both(rod((.70, BASE, .73), (.80, BASE, .73), .20, 'cast', 24, .02))
    both(rod((.62, BASE, .55), (.62, BASE, .92), .055, 'worn', 14, .01))
    rod((-.40, BASE - .16, .72), (.40, BASE - .16, .72), .034, 'black', 14, .004)
    both(rod((.38, BASE - .16, .72), (.66, BASE - .14, .72), .017, 'chrome', 12))
    rod((0, .95, .66), (0, BASE - .2, .70), .032, 'worn', 14)
    wheel_bits()
    # tanks: diesel on the left with the steps, battery on the right
    box((-.56, 1.02, .82), (.40, .82, .46), 'black', .07, 4)
    box((-.52, .52, .90), (.30, .30, .36), 'black', .05, 3)
    rod((-.58, 1.24, 1.05), (-.58, 1.24, 1.09), .05, 'yellow', 18, .01)
    for side, y in ((-1, .98), (1, .98)):
        for k, (z, out) in enumerate(((.46, .92), (.74, .86), (1.02, .80))):
            box((side * out, y, z), (.24, .40, .03), 'worn', .006, 1)
            for t in range(5):
                box((side * out, y - .16 + t * .08, z + .018), (.22, .014, .012), 'steel', .004, 1)
        for d in (-.21, .21):
            box((side * .87, y + d, .76), (.16, .022, .66), 'black', .006, 1, shift=(-side * .08, 0))
    box((.54, 1.02, .82), (.36, .74, .42), 'black', .05, 3)
    # three-point linkage, tow hook, shaft and couplings behind
    for s in (-1, 1):
        pipe([(s * .24, -.30, .62), (s * .36, -.75, .56), (s * .43, -1.22, .52)], .030, 'cast', 10)
        rod((s * .455, -1.22, .52), (s * .40, -1.22, .52), .058, 'steel', 18, .008)
        rod((s * .30, -.40, 1.24), (s * .39, -.82, 1.20), .034, 'cast', 12)
        rod((s * .39, -.82, 1.20), (s * .385, -.84, .57), .020, 'worn', 10)
        rod((s * .388, -.83, 1.02), (s * .387, -.836, .78), .032, 'worn', 12, .006)
        rod((s * .34, -.36, .70), (s * .33, -.60, 1.18), .034, 'black', 14, .004)
    rod((0, -.42, 1.12), (0, -.80, 1.05), .026, 'worn', 12)
    rod((0, -.74, 1.06), (0, -1.02, 1.00), .038, 'steel', 14, .006)
    rod((0, -.40, .76), (0, -.55, .76), .035, 'steel', 12, .004)
    plate([(-.40, .60), (-.40, .94), (-.60, .94), (-.60, .90)], -.14, .14, 'black', .006)
    box((0, -.62, .44), (.10, .66, .05), 'cast', .01)
    box((0, -.94, .50), (.12, .09, .16), 'cast', .015)
    rod((0, -.94, .40), (0, -.94, .64), .020, 'steel', 12, .004)
    for k in range(4):
        x = -.21 + k * .14
        rod((x, -.38, 1.34), (x, -.47, 1.34), .030, 'cast', 14, .005)
        rod((x, -.47, 1.34), (x, -.482, 1.34), .034, ('red', 'yellow', 'red', 'yellow')[k], 14, .004)
    # rear lamps on the mudguards, number plate
    both(box((1.10, -1.035, 1.36), (.20, .05, .10), 'black', .012))
    both(box((1.145, -1.062, 1.36), (.085, .018, .075), 'amber', .008))
    both(box((1.05, -1.062, 1.36), (.085, .018, .075), 'red', .008))
    save('tractor_frame', 1024, light=True)


def cab():
    fresh()
    # floor and pillars; the panes lean out towards the roof
    box((0, .38, 1.36), (1.40, 1.76, .12), 'black', .03, 3)
    feet = {'a': (.60, 1.25), 'b': (.70, .42), 'c': (.62, -.52)}
    tops = {'a': (.70, 1.12), 'b': (.745, .42), 'c': (.70, -.52)}
    for k in feet:
        (x, y), (u, v) = feet[k], tops[k]
        thing = pipe([(x, y, 1.40), (x + (u - x) * .5 + .012, y + (v - y) * .5, 2.16), (u, v, 2.92)], .034 if k != 'b' else .026, 'black', 8, 2)
        both(thing)
    for z, t in ((1.45, 0), (2.88, 1)):
        a = [(feet[k][0] + (tops[k][0] - feet[k][0]) * t, feet[k][1] + (tops[k][1] - feet[k][1]) * t) for k in 'abc']
        ring = [(x, y, z) for x, y in a] + [(-x, y, z) for x, y in reversed(a)]
        for p, q in zip(ring, ring[1:] + ring[:1]):
            rod(p, q, .030, 'black', 8)
    box((0, .30, 2.875), (1.36, 1.60, .05), 'seat', .01)
    # the cowl below the windscreen
    box((0, 1.20, 1.52), (.92, .18, .34), 'black', .04, 3)
    # seat with arms, on its spring
    box((0, .08, 1.56), (.34, .36, .26), 'black', .05, 3, (.8, .8))
    box((0, .10, 1.74), (.52, .50, .13), 'seat', .05, 4)
    back = box((0, -.14, 2.06), (.50, .13, .58), 'seat', .055, 4)
    turned(back, 'X', .13, (0, -.14, 1.8))
    box((0, -.215, 2.43), (.28, .09, .16), 'seat', .04, 4)
    both(box((.30, .12, 1.98), (.08, .40, .055), 'seat', .022, 3))
    # column, wheel, screen, levers
    rod((0, .98, 1.44), (0, .72, 2.00), .042, 'black', 14, .006)
    ring = []
    for k in range(29):
        t = TAU * k / 28
        ring.append((math.sin(t) * .20, .72 - math.cos(t) * .085, 2.02 - math.cos(t) * -.18))
    pipe(ring, .014, 'black', 8, 1)
    for t in (0, TAU / 3, 2 * TAU / 3):
        rod((0, .72, 2.01), (math.sin(t) * .19, .72 - math.cos(t) * .08, 2.02 + math.cos(t) * .17), .011, 'cast', 8)
    box((0, 1.06, 1.86), (.42, .10, .24), 'black', .035, 3)
    box((.40, .56, 2.10), (.03, .24, .17), 'black', .01)
    box((.382, .56, 2.10), (.006, .21, .14), 'lens', .003, 1)
    box((.46, .26, 1.72), (.20, .62, .36), 'black', .04, 3)
    for k in range(4):
        rod((.42, .34 + k * .06, 1.90), (.41, .35 + k * .06, 2.00), .008, 'steel', 8)
        rod((.41, .35 + k * .06, 1.99), (.41, .352 + k * .06, 2.03), .017, ('red', 'yellow', 'cast', 'cast')[k], 10, .004)
    # mirrors
    both(pipe([(.70, 1.10, 2.66), (.90, 1.20, 2.68), (1.04, 1.22, 2.62)], .014, 'black', 8))
    both(box((1.06, 1.20, 2.44), (.20, .06, .36), 'black', .03, 3))
    both(box((1.06, 1.165, 2.44), (.165, .006, .31), 'chrome', .004, 1))
    # work lamps under the roof, front and back; handles; wiper
    for y, way in ((1.33, 1), (-.60, -1)):
        for x in (-.56, -.36, .36, .56):
            box((x, y, 2.875), (.13, .07, .085), 'black', .018, 3)
            box((x, y + way * .036, 2.875), (.105, .012, .062), 'lens', .005, 1)
    both(pipe([(.735, .50, 1.62), (.79, .50, 1.66), (.80, .50, 2.10), (.75, .50, 2.14)], .012, 'steel', 8))
    pipe([(.02, 1.265, 1.70), (.12, 1.235, 2.0), (.20, 1.205, 2.30)], .008, 'black', 6)
    pipe([(.14, 1.262, 1.86), (.27, 1.195, 2.44)], .011, 'black', 6, 1)
    # flashing lamp
    rod((-.52, -.34, 3.08), (-.52, -.34, 3.13), .062, 'black', 20, .008)
    rod((-.52, -.34, 3.13), (-.52, -.34, 3.25), .056, 'amber', 22, .018, .047)
    save('tractor_cab', 1024, light=True)


def glass():
    fresh()
    feet = {'a': (.60, 1.25), 'b': (.70, .42), 'c': (.62, -.52)}
    tops = {'a': (.70, 1.12), 'b': (.745, .42), 'c': (.70, -.52)}
    def pane(p, q, s=1, t=1):
        a, b = (feet[p][0] * s, feet[p][1]), (feet[q][0] * t, feet[q][1])
        c, d = (tops[p][0] * s, tops[p][1]), (tops[q][0] * t, tops[q][1])
        rows = []
        for i in range(5):
            u = i / 4
            row = []
            for k in range(7):
                v = k / 6
                x = (a[0] * (1 - v) + b[0] * v) * (1 - u) + (c[0] * (1 - v) + d[0] * v) * u
                y = (a[1] * (1 - v) + b[1] * v) * (1 - u) + (c[1] * (1 - v) + d[1] * v) * u
                if p == q:
                    y += (1 if y > 0 else -1) * .05 * (1 - (2 * v - 1) ** 2)
                row.append((x, y, 1.47 + 1.40 * u))
            rows.append(row)
        skin(rows, 'lens', angle=80)
    pane('a', 'a', -1, 1)
    pane('c', 'c', 1, -1)
    for s in (1, -1):
        pane('b', 'a', s, s)
        pane('c', 'b', s, s)
    import bpy as b
    for o in b.context.scene.objects:          # every pane looks out
        o.data.update()
        for p in o.data.polygons:
            c = p.center
            if p.normal.x * c.x + p.normal.y * (c.y - .36) < 0:
                p.flip()
    save('tractor_glass', plain=(.55, .68, .70, .17))


def rim():
    """Radius 0.5 of the rim, one metre wide; the game stretches it. The outside is +x."""
    fresh()
    well = [(-.42, .555), (-.44, .565), (-.46, .55), (-.44, .515), (-.30, .50), (-.12, .445), (.12, .445), (.30, .50), (.44, .515), (.46, .55), (.44, .565), (.42, .555)]
    lathe(well, 'paint', 56)
    dish = [(.10, .447), (.06, .42), (.05, .36), (.09, .31), (.16, .27), (.20, .24), (.20, .10), (.20, .0005)]
    lathe(dish, 'paint', 56)
    lathe([(x - .05, r) for x, r in dish], 'paint', 40)
    lathe([(.20, .145), (.27, .14), (.30, .12), (.31, .0005)], 'cast', 36)
    bolts(.20, .195, 10, .020, way=1.6)
    bolts(.30, .085, 6, .012, 'worn', way=1.5)
    bolts(.055, .385, 8, .018, way=1.6, start=.2)
    for k in range(8):                       # pressed windows in the dish
        t = TAU * k / 8
        thing = rod((.065, math.cos(t) * .345, math.sin(t) * .345), (.115, math.cos(t) * .335, math.sin(t) * .335), .036, 'black', 14, .004)
    rod((.36, .47, .0), (.44, .44, 0), .008, 'steel', 8)
    save('rim', 512)


def carcass(round_=.0, deep=.0):
    """Radius 1 outside, half width 0.5: the bare tyre under the lugs. Half of its profile."""
    side = [(.33, .545), (.385, .56), (.43, .60), (.475, .67), (.497, .75), (.49, .83), (.462, .885), (.42, .915), (.30, .928), (.15, .934), (0, .936)]
    return [(-x, r) for x, r in side] + list(reversed(side[:-1]))


def crown(x):
    """How far out the bare tyre is at x."""
    pts = [(0, .936), (.15, .934), (.30, .928), (.42, .915), (.462, .885), (.49, .83)]
    x = abs(x)
    for (a, p), (b, q) in zip(pts, pts[1:]):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return .83


def lug(way, wide, high, stuff='rubber', twist=0.0):
    """A bar of rubber along `way`, places of (x, angle), standing on the tyre."""
    rows = []
    for i, (x, t) in enumerate(way):
        a = way[max(i - 1, 0)]
        b = way[min(i + 1, len(way) - 1)]
        dx, dt = b[0] - a[0], (b[1] - a[1])
        n = math.hypot(dx, dt) or 1
        nx, nt = -dt / n, dx / n
        row = []
        for off, up in ((-.62, -.02), (-.42, high), (.42, high), (.62, -.02)):
            px, pt = x + nx * off * wide, t + nt * off * wide
            r = crown(px) + up * (1.0 if abs(x) < .43 else .75)
            row.append((px, r * math.cos(pt), r * math.sin(pt)))
        rows.append(row)
    return skin(rows, stuff, closed=True, caps=True, angle=30)


def writing():
    """Raised rings and marks on the side wall."""
    for s in (-1, 1):
        lathe([(s * .474, .665), (s * .484, .672), (s * .482, .688), (s * .478, .69)], 'rubber', 64)
        for k in range(26):
            if k % 13 in (5, 6, 7, 11, 12):
                continue
            t = TAU * k / 26
            thing = box((s * .497, .745, 0), (.012, .055, .075 if k % 3 else .04), 'rubber', .003, 1)
            turned(thing, 'X', t)


def tyre_field():
    fresh()
    lathe(carcass(), 'rubber', 64)
    many = 20
    for k in range(many):
        for s in (-1, 1):
            t = TAU * (k + (.5 if s > 0 else 0)) / many
            lug([(s * -.025, t), (s * .10, t - .055), (s * .24, t - .125), (s * .38, t - .20), (s * .455, t - .235), (s * .488, t - .245)], .072, .064)
    writing()
    save('tyre_field', 1024)


def tyre_road():
    fresh()
    lathe(carcass(), 'rubber', 64)
    many = 30
    for k in range(many):
        t = TAU * k / many
        lug([(-.085, t + .012), (.0, t - .012), (.085, t + .012)], .155, .040)
        for s in (-1, 1):
            u = t + TAU / many / 2
            lug([(s * .135, u), (s * .20, u - .015), (s * .285, u - .02)], .150, .040)
            lug([(s * .33, t), (s * .41, t - .01), (s * .462, t - .012), (s * .486, t - .012)], .140, .038)
    writing()
    save('tyre_road', 1024)


def tyre_mud():
    fresh()
    lathe(carcass(), 'rubber', 64)
    many = 13
    for k in range(many):
        for s in (-1, 1):
            t = TAU * (k + (.5 if s > 0 else 0)) / many
            lug([(s * -.06, t + .02), (s * .10, t - .03), (s * .24, t - .11), (s * .36, t - .215), (s * .455, t - .28), (s * .489, t - .295)], .098, .115)
    writing()
    save('tyre_mud', 1024)


def loader(painted):
    """The front loader: its arms turn about (1.95, 1.62), a pin through both posts. What is painted is a file of its own, for the game tints it."""
    fresh()
    for s in (1, -1):
        box((s * .50, 1.95, 1.20), (.10, .20, .90), 'black', .02, 3)
        box((s * .38, 1.95, .86), (.30, .24, .12), 'black', .02, 3)
        plate([(1.86, 1.70), (1.86, 1.54), (2.4, 1.50), (3.30, 1.50), (3.52, 1.42), (4.12, .62), (4.24, .62), (4.24, .74), (3.62, 1.58), (3.36, 1.70)], s * .515, s * .605, 'paint', .014, 2)
        rod((s * .49, 1.95, 1.62), (s * .63, 1.95, 1.62), .045, 'steel', 18, .006)
        rod((s * .56, 2.02, 1.02), (s * .56, 2.72, 1.34), .048, 'black', 16, .006)
        rod((s * .56, 2.72, 1.34), (s * .56, 3.06, 1.50), .026, 'chrome', 14)
        rod((s * .56, 3.20, 1.76), (s * .56, 3.80, 1.52), .042, 'black', 16, .006)
        rod((s * .56, 3.80, 1.52), (s * .56, 4.14, 1.02), .024, 'chrome', 14)
        plate([(3.10, 1.68), (3.32, 1.68), (3.24, 1.82), (3.16, 1.82)], s * .52, s * .60, 'black', .006)
        pipe([(s * .625, 2.0, 1.66), (s * .635, 2.7, 1.66), (s * .635, 3.3, 1.68), (s * .63, 3.8, 1.30)], .012, 'black', 8)
        plate([(4.10, .50), (4.28, .50), (4.28, 1.06), (4.12, 1.06)], s * .47, s * .65, 'black', .01)
    rod((-.52, 3.42, 1.58), (.52, 3.42, 1.58), .055, 'paint', 18)
    # the bucket: a bent sheet between two cheeks, with a worn edge and teeth
    curve = [(5.12, .12), (4.62, .10), (4.44, .13), (4.33, .24), (4.29, .42), (4.31, .66), (4.38, .84), (4.50, .95)]
    skin([[(-1.12, y, z), (1.12, y, z)] for y, z in curve], 'black', .03)
    for s in (1, -1):
        plate(curve + [(4.62, .93)], s * 1.10, s * 1.13, 'black', .006)
    box((0, 5.11, .118), (2.28, .14, .035), 'steel', .008)
    for k in range(9):
        x = -1.04 + k * .26
        box((x, 5.24, .118), (.075, .20, .045), 'steel', .01, 1, (.8, 1))
    for k in range(4):
        box((-.75 + k * .5, 4.30, .5), (.04, .06, .5), 'black', .008)
    for o in list(bpy.context.scene.objects):
        if (o.data.materials[0].name == 'paint') != painted:
            bpy.data.objects.remove(o)
    save('loader_paint' if painted else 'loader_iron', 512 if painted else 1024)


PARTS = dict(tractor_paint=paint, tractor_frame=frame, tractor_cab=cab, tractor_glass=glass, rim=rim, tyre_field=tyre_field, tyre_road=tyre_road, tyre_mud=tyre_mud, loader_paint=lambda: loader(True), loader_iron=lambda: loader(False))
if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        PARTS[part]()
