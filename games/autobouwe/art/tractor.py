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
    # the maker's name
    both(box((.413, 1.98, 1.69), (.016, .80, .165), 'black', .006))
    letters('ARON', (.424, 1.98, 1.69), .105, 'chrome', 'right')
    letters('ARON', (-.424, 1.98, 1.69), .105, 'chrome', 'left')
    box((0, 3.594, 1.565), (.34, .012, .074), 'black', .004)
    letters('ARON', (0, 3.603, 1.565), .046, 'chrome', 'ahead', .004)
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


def arms():
    """The front loader's arms on their posts. They turn about (1.95, 1.62)."""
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


def bucket():
    """A bent sheet between two cheeks, with a worn edge and teeth."""
    fresh()
    curve = [(5.12, .12), (4.62, .10), (4.44, .13), (4.33, .24), (4.29, .42), (4.31, .66), (4.38, .84), (4.50, .95)]
    skin([[(-1.12, y, z), (1.12, y, z)] for y, z in curve], 'black', .03)
    for s in (1, -1):
        plate(curve + [(4.62, .93)], s * 1.10, s * 1.13, 'black', .006)
    box((0, 5.11, .118), (2.28, .14, .035), 'steel', .008)
    for k in range(9):
        box((-1.04 + k * .26, 5.24, .118), (.075, .20, .045), 'steel', .01, 1, (.8, 1))
    for k in range(4):
        box((-.75 + k * .5, 4.30, .5), (.04, .06, .5), 'black', .008)
    save('bucket', 1024)


def spikes():
    """A frame with two long tines and two short ones, for a round bale."""
    fresh()
    for z in (.46, 1.04):
        box((0, 4.32, z), (1.36, .08, .08), 'black', .012)
    for x in (-.62, -.3, .3, .62):
        box((x, 4.32, .75), (.06, .07, .56), 'black', .01)
    for x, z, far in ((-.34, .60, 5.5), (.34, .60, 5.5), (-.2, 1.04, 4.8), (.2, 1.04, 4.8)):
        rod((x, 4.30, z), (x, 4.42, z), .042, 'cast', 14, .006)
        rod((x, 4.40, z), (x, far, z), .024, 'steel', 12, 0, .004)
    save('spikes', 512)


def blade():
    """A snow plough on the nose, turned a little so that the snow goes to the right."""
    turn = math.radians(-17)
    def at(x, y, z):
        return (x * math.cos(turn) - y * math.sin(turn), 4.34 + x * math.sin(turn) + y * math.cos(turn), z)
    curve = [(.16, .10), (.06, .20), (.00, .38), (.00, .60), (.05, .80), (.15, .96), (.24, 1.02)]
    skin([[at(-1.5 + 3.0 * k / 12, y, z) for k in range(13)] for y, z in curve], 'paint', .028)
    for k in range(7):                       # ribs behind it
        x = -1.41 + k * .47
        skin([[at(x, y - .012, z), at(x, y - .12, z)] for y, z in curve[:6]], 'black', .02)
    for z, y in ((.30, -.09), (.78, -.08)):
        rod(at(-1.44, y, z), at(1.44, y, z), .038, 'black', 12, .004)
    lip = skin([[at(-1.5 + 3.0 * k / 12, .165 + d, z) for k in range(13)] for d, z in ((-.01, .15), (.03, .035))], 'worn', .03)
    # push frame with its rams, round the weights
    for s in (1, -1):
        pipe([(s * .30, 3.20, .62), (s * .50, 3.5, .56), (s * .50, 4.0, .52), at(s * .42, -.14, .44)], .045, 'black', 12)
        rod((s * .50, 3.62, .60), at(s * .95, -.12, .56), .030, 'black', 12, .004)
        pole = at(s * 1.46, .06, .98)
        rod(pole, (pole[0], pole[1], 1.72), .011, 'black', 8)
        rod((pole[0], pole[1], 1.56), (pole[0], pole[1], 1.74), .030, 'orange', 12, .006)


def bale():
    """A round bale, 1.25 m across and 1.2 m wide, lying on its side about the x axis. Its middle is the origin."""
    fresh()
    profile = [(-.60, .0005), (-.605, .12), (-.60, .22), (-.61, .34), (-.60, .46), (-.585, .56), (-.54, .612)]
    middle = [(-.4, .622), (-.2, .628), (0, .63), (.2, .628), (.4, .622)]
    lathe(profile + middle + [(-x, r) for x, r in reversed(profile)], 'straw', 40, 60)
    for k in range(9):
        x = -.48 + k * .12
        lathe([(x - .004, .628), (x, .636), (x + .004, .628)], 'white', 40, 60)
    # a spiral of loose straw at both ends
    for s in (-1, 1):
        way = [(s * .606, math.cos(k * .42) * (.04 + k * .0072), math.sin(k * .42) * (.04 + k * .0072)) for k in range(70)]
        pipe(way, .010, 'straw', 5, 0)
    save('bale', 512)


def lamps_behind(y, z, x, plate_z=None):
    for s in (1, -1):
        box((s * x, y, z), (.30, .06, .12), 'black', .012)
        box((s * (x + .07), y - .032, z), (.11, .018, .085), 'amber', .008)
        box((s * (x - .06), y - .032, z), (.12, .018, .085), 'red', .008)


def drawbar(far, z, wide=.42):
    """From the tractor's hook (0, -0.94, 0.50) back to the frame."""
    rod((0, -.94, .535), (0, -.94, .565), .075, 'cast', 20, .008)
    pipe([(0, -.98, .55), (0, -1.25, .56), (0, -1.5, .60)], .05, 'cast', 12)
    for s in (1, -1):
        box_ = rod((0, -1.40, .60), (s * wide, far, z), .052, 'cast', 8, .008)
    rod((.20, -1.72, .30), (.20, -1.72, 1.06), .036, 'worn', 14, .006)       # the leg it stands on when alone
    box((.20, -1.72, .29), (.18, .18, .03), 'worn', .008)
    pipe([(-.07, -.48, 1.34), (-.10, -.9, 1.20), (-.10, -1.3, .86), (-.1, -1.9, .78), (-.2, far, z)], .013, 'black', 8)
    pipe([(.07, -.48, 1.34), (.05, -.9, 1.12), (.04, -1.3, .80), (.0, -1.9, .74), (.1, far, z)], .013, 'black', 8)


def axle(y, z, x):
    rod((-x, y, z), (x, y, z), .055, 'cast', 14, .006)
    for s in (1, -1):
        rod((s * (x - .06), y, z), (s * (x + .03), y, z), .12, 'cast', 20, .01)


def tipper():
    """A tipping trailer full of grain."""
    drawbar(-2.25, .84)
    for s in (1, -1):
        box((s * .42, -4.15, .84), (.10, 3.9, .16), 'cast', .015)
        for y in (-4.10, -5.16):
            box((s * .42, y, .68), (.09, .42, .18), 'cast', .02, 2, (.5, 1))
    for y in (-2.3, -3.2, -4.62, -5.9):
        box((0, y, .84), (.86, .09, .12), 'cast', .012)
    for y in (-4.10, -5.16):
        axle(y, .53, .80)
    # the body: floor, sides that lean out, ribs, a rim on top
    y0, y1, lo, hi, w0, w1 = -2.12, -6.18, 1.10, 2.34, 1.12, 1.24
    box((0, (y0 + y1) / 2, 1.06), (2.24, y0 - y1, .08), 'paint', .012)
    sides = [((-w0, y0), (w0, y0), (-w1, y0 + .08), (w1, y0 + .08)), ((w0, y0), (w0, y1), (w1, y0 + .08), (w1, y1 - .03)), ((-w0, y1), (-w0, y0), (-w1, y1 - .03), (-w1, y0 + .08)), ((w0, y1), (-w0, y1), (w1, y1 - .03), (-w1, y1 - .03))]
    for a, b, c, d in sides:
        skin([[(*a, lo), (*b, lo)], [(*c, hi), (*d, hi)]], 'paint', .035)
        rod((*c, hi), (*d, hi), .045, 'paint', 8)
    for s in (1, -1):
        for k in range(7):
            y = y0 - .30 - k * .59
            rod((s * (w0 + .015), y, lo), (s * (w1 + .012), y, hi - .03), .042, 'paint', 4)
        rod((s * (w0 + .03), y0, lo + .02), (s * (w0 + .03), y1, lo + .02), .05, 'paint', 4)
        letters('ARON', (s * 1.225, -3.92, 1.84), .26, 'white', 'right' if s > 0 else 'left', .012)
    for x in (-.8, -.27, .27, .8):
        rod((x, y1 - .02, lo), (x * 1.08, y1 - .055, hi - .03), .042, 'paint', 4)
    # latches, ram, ladder
    for s in (1, -1):
        rod((s * .98, y1 - .06, lo + .02), (s * 1.10, y1 - .09, hi), .022, 'steel', 10)
    rod((0, -2.02, .80), (0, -2.02, 1.9), .085, 'black', 20, .012)
    rod((0, -2.02, 1.9), (0, -2.02, 2.05), .05, 'chrome', 16)
    for x in (-.62, -.34):
        rod((x, -2.06, 1.1), (x - .02, -1.99, 2.3), .014, 'steel', 8)
    for k in range(5):
        rod((-.62, -2.05 + k * .015, 1.25 + k * .24), (-.34, -2.05 + k * .015, 1.25 + k * .24), .012, 'steel', 8)
    # mudguards
    for s in (1, -1):
        box((s * .98, -4.63, 1.075), (.36, 1.9, .02), 'black', .006)
        box((s * .98, -6.06, .86), (.34, .015, .40), 'rubber', .004)
    box((0, -6.18, .80), (2.1, .07, .12), 'cast', .012)
    lamps_behind(-6.21, .80, .85)
    # the grain, heaped
    rows = []
    for i in range(23):
        v = i / 22
        row = []
        for k in range(17):
            u = k / 16
            hump = (math.sin(math.pi * u) * math.sin(math.pi * v)) ** .7
            row.append(((-1.19 + 2.38 * u), y0 + .02 + (y1 - y0 - .02) * v, 2.12 + .34 * hump + .02 * math.sin(u * 19 + v * 31) + .015 * math.sin(v * 53 - u * 23)))
        rows.append(row)
    skin(rows, 'grain', angle=80)


def tank():
    """A slurry tanker, one axle with large wheels."""
    drawbar(-2.5, .92)
    for s in (1, -1):
        box((s * .42, -4.2, .92), (.12, 3.6, .18), 'cast', .015)
    for y in (-2.9, -4.4, -5.8):
        box((0, y, .98), (1.05, .12, .20), 'cast', .02)
    box((0, -4.45, .80), (.5, .3, .2), 'cast', .03)
    axle(-4.45, .76, .98)
    # the tank, its ends domed; bands round it
    r, z = .86, 1.80
    prof = [(-6.36, .0005), (-6.35, .22), (-6.31, .44), (-6.24, .62), (-6.13, .76), (-5.98, .84), (-5.85, r), (-2.75, r), (-2.62, .84), (-2.47, .76), (-2.36, .62), (-2.29, .44), (-2.25, .22), (-2.24, .0005)]
    def round_(profile, stuff, sides=56):
        rows = [[(rr * math.cos(TAU * k / sides), y, z + rr * math.sin(TAU * k / sides)) for k in range(sides)] for y, rr in profile]
        return skin(rows, stuff, closed=True, angle=40)
    round_(prof, 'paint')
    for y in (-2.85, -3.75, -5.15, -5.80):
        round_([(y - .045, r), (y - .04, r + .018), (y + .04, r + .018), (y + .045, r)], 'paint')
    for s in (1, -1):
        letters('ARON', (s * .905, -4.45, 1.98), .24, 'white', 'right' if s > 0 else 'left', .03)
        # mudguards
        g = arch(.86, 20, 160, .86, 1.44, 'paint', .024, .04, 20, -4.45, .76)
        if s < 0:
            g.data.transform(Matrix.Scale(-1, 4, (1, 0, 0)))
            g.data.flip_normals()
    # hatch, rails and ladder
    rod((0, -3.3, 2.64), (0, -3.3, 2.76), .27, 'steel', 32, .012)
    rod((0, -3.3, 2.76), (0, -3.3, 2.79), .31, 'steel', 32, .01)
    rod((-.2, -3.3, 2.81), (.2, -3.3, 2.81), .018, 'worn', 8)
    for x in (.30, .62):
        pipe([(x, -2.12, .98), (x, -2.12, 2.0), (x, -2.30, 2.62), (x, -2.75, 2.72)], .017, 'steel', 8)
    for k in range(7):
        rod((.30, -2.12, 1.10 + k * .20), (.62, -2.12, 1.10 + k * .20), .013, 'steel', 8)
    # the pump in front, the pipe under the belly, the plate that spreads behind
    rod((-.30, -2.02, 1.12), (-.30, -2.42, 1.12), .18, 'black', 24, .02)
    rod((-.30, -1.96, 1.12), (-.30, -2.04, 1.12), .10, 'worn', 18, .01)
    pipe([(-.30, -2.2, 1.28), (-.30, -2.2, 1.6), (-.30, -2.3, 2.2), (-.24, -2.7, 2.72)], .04, 'black', 12)
    rod((0, -6.30, 1.22), (0, -6.62, 1.22), .10, 'steel', 22, .01)
    rod((0, -6.42, 1.22), (0, -6.46, 1.22), .155, 'cast', 22, .006)
    pipe([(0, -6.58, 1.22), (0, -6.74, 1.24), (0, -6.86, 1.30)], .07, 'worn', 14)
    plate_ = box((0, -6.98, 1.44), (.40, .02, .34), 'worn', .006, 1, (1.4, 1))
    turned(plate_, 'X', .5, (0, -6.98, 1.44))
    pipe([(.93, -2.8, 1.14), (.97, -3.4, 1.16), (.97, -3.5, 1.16)], .075, 'black', 14)
    box((0, -6.06, .86), (2.2, .07, .12), 'cast', .012)
    lamps_behind(-6.10, .86, .9)


def plough():
    """A plough with four pairs of bodies: one row for each way across the field. It hangs on the three-point linkage."""
    for s in (1, -1):
        rod((s * .43, -1.22, .52), (s * .16, -1.36, 1.22), .045, 'paint', 8, .006)
        rod((s * .47, -1.22, .52), (s * .36, -1.22, .52), .034, 'steel', 12, .004)
    box((0, -1.36, 1.24), (.44, .14, .16), 'paint', .02)
    rod((0, -1.02, 1.00), (0, -1.34, 1.22), .032, 'worn', 12)
    rod((0, -1.30, 1.06), (0, -1.75, 1.06), .13, 'cast', 24, .02)            # it turns over about this
    rod((.18, -1.42, 1.26), (.10, -1.78, 1.12), .034, 'black', 14, .004)
    a, b = Vector((-.42, -1.72, 1.06)), Vector((.92, -4.55, 1.06))
    way = (b - a).normalized()
    beam = box((0, 0, 0), (.16, (b - a).length + .3, .16), 'paint', .02)
    beam.data.transform(Matrix.Translation((a + b) / 2) @ Matrix.Rotation(math.atan2(-way.x, way.y), 4, 'Z'))
    box((-.16, -1.74, 1.06), (.60, .16, .18), 'paint', .02)
    for k in range(4):
        c = a.lerp(b, .10 + k * .27)
        for up in (1, -1):
            def at(x, y, z):
                return (c.x + x, c.y + y, 1.06 + up * z)
            # the leg, the mouldboard twisting back and over, the share, the point
            pipe([at(0, -.02, -.06), at(0, .0, -.30), at(0, .10, -.52), at(.0, .16, -.66)], .036, 'cast', 8)
            rows = []
            for i in range(9):
                u = i / 8
                row = []
                for j in range(7):
                    v = j / 6
                    roll = .15 + 1.15 * u * u
                    y = .30 - .92 * u - .10 * v
                    x = .02 + .42 * u ** 1.4 + (v ** 1.6) * .30 * math.sin(roll) + .10 * v * v
                    z = -.86 + v * .50 * math.cos(roll * .55) + .05 * u
                    row.append(at(x, y, z))
                rows.append(row)
            skin(rows, 'steel', .014, angle=70)
            skin([[at(-.02, .46, -.93), at(.0, .36, -.82)], [at(.10, .16, -.93), at(.07, .10, -.80)], [at(.26, -.12, -.92), at(.20, -.16, -.80)]], 'worn', .022)
            rod(at(-.04, .20, -.80), at(-.04, -.42, -.84), .030, 'cast', 6, .004)
    # the wheel that holds the depth
    pipe([(.86, -4.3, 1.06), (1.22, -4.4, 1.05), (1.30, -4.5, .60), (1.30, -4.6, .34)], .036, 'cast', 10)
    lathe_ = lathe([(1.36, .10), (1.36, .22), (1.34, .30), (1.42, .33), (1.52, .33), (1.60, .30), (1.58, .22), (1.58, .10)], 'rubber', 36)
    moved(lathe_, (0, -4.62, .34))
    rod((1.28, -4.62, .34), (1.62, -4.62, .34), .05, 'steel', 14, .006)


def flat():
    """A flat trailer for bales; the bales are files of their own."""
    drawbar(-2.3, .92)
    for s in (1, -1):
        box((s * .45, -4.7, .92), (.10, 4.8, .18), 'cast', .015)
        box((s * 1.20, -4.7, 1.09), (.06, 5.1, .16), 'paint', .012)
        for y in (-5.0, -6.06):
            box((s * .45, y, .72), (.09, .42, .2), 'cast', .02, 2, (.5, 1))
    for k in range(8):
        box((0, -2.4 - k * .66, .98), (2.36, .07, .10), 'cast', .01)
    for k in range(17):                      # planks
        box((-1.12 + k * .14, -4.7, 1.075), (.132, 5.06, .045), 'worn' if k % 5 == 2 else 'plank', .006, 1)
    for y in (-5.0, -6.06):
        axle(y, .53, .80)
    # the racks at both ends
    for y in (-2.17, -7.23):
        for x in (-1.12, 0, 1.12):
            rod((x, y, 1.05), (x, y, 2.40), .034, 'paint', 8)
        for z in (1.45, 1.92, 2.38):
            rod((-1.14, y, z), (1.14, y, z), .030, 'paint', 8)
    box((0, -2.13, 2.15), (1.3, .02, .30), 'paint', .006)
    box((0, -7.27, .86), (2.3, .07, .14), 'cast', .012)
    lamps_behind(-7.31, .86, .95)
    letters('ARON', (0, -7.275, 1.69), .20, 'white', 'behind', .012)


def portal():
    """The wash: a portal on wheels that rolls over the vehicle. The brushes are files of their own."""
    for s in (1, -1):
        box((s * 2.95, 0, 1.98), (.34, .78, 3.5), 'white', .04, 3)
        box((s * 2.95, 0, .20), (.46, 1.9, .26), 'cast', .04, 3)
        for y in (-.68, .68):
            rod((s * 2.84, y, .15), (s * 3.06, y, .15), .15, 'steel', 24, .01)
            box((s * 2.95, y * 1.36, .30), (.40, .05, .34), 'rubber', .01)
        for k in range(8):                   # stripes, for whoever walks there
            box((s * 2.95, .394, .55 + k * .11), (.342, .012, .055), 'orange' if k % 2 else 'white', .002, 1)
            box((s * 2.95, -.394, .55 + k * .11), (.342, .012, .055), 'orange' if k % 2 else 'white', .002, 1)
        for y in (.44, -.44):                # pipes with nozzles, one row for foam and one for water
            rod((s * 2.72, y, .4), (s * 2.72, y, 3.5), .026, 'steel', 12)
            for k in range(8):
                rod((s * 2.72, y, .55 + k * .38), (s * 2.62, y, .55 + k * .38), .018, 'amber', 10, .003)
        box((s * 2.75, .22, 1.7), (.06, .14, 2.9), 'cast', .01)
        box((s * 2.95, 0, 1.5), (.36, .40, .55), 'cast', .02)
        box((s * 3.13, 0, 1.55), (.012, .28, .34), 'amber', .004)
    box((0, 0, 3.92), (6.3, .84, .44), 'white', .05, 3)
    for y in (.426, -.426):
        box((0, y, 3.92), (3.3, .012, .30), 'black', .004)
        letters('ARON WASSTRAAT', (0, y * 1.02, 3.92), .19, 'white', 'ahead' if y > 0 else 'behind', .01)
        rod((-2.6, y, 3.62), (2.6, y, 3.62), .026, 'steel', 12)
        for k in range(12):
            rod((-2.42 + k * .44, y, 3.62), (-2.42 + k * .44, y, 3.52), .018, 'amber', 10, .003)
    for s in (1, -1):
        box((s * 2.2, .44, 3.92), (.22, .04, .16), 'lens', .01)
        box((s * 2.2, -.44, 3.92), (.22, .04, .16), 'lens', .01)
    pipe([(3.05, 0, 3.7), (3.3, 0, 3.9), (3.3, .1, 2.2), (3.2, .2, .5)], .045, 'black', 12)


def brush():
    """A wash brush of 1 m length and radius 0.5 about the x axis: rows of soft strips round a tube."""
    import random
    r = random.Random(3)
    rod((-.5, 0, 0), (.5, 0, 0), .07, 'steel', 16)
    for row in range(12):
        x = -.46 + row * .084
        for k in range(17):
            a = k * TAU / 17 + row * .37 + r.uniform(-.06, .06)
            far = .5 * r.uniform(.93, 1.02)
            curl = r.uniform(.10, .26)
            rows = []
            for j in range(3):
                u = j / 2
                q, b = .06 + (far - .06) * u, a - curl * u * u
                w = .062 * (.45 + .75 * u)
                rows.append([(x - w, math.cos(b) * q, math.sin(b) * q), (x + w, math.cos(b) * q, math.sin(b) * q)])
            skin(rows, 'white' if (row // 3) % 3 == 1 else 'blue', .006)


from shop import pair


def one(name, make, size, light=False):
    fresh()
    make()
    save(name, size, light)


PARTS = dict(tractor_paint=paint, tractor_frame=frame, tractor_cab=cab, tractor_glass=glass, rim=rim, tyre_field=tyre_field, tyre_road=tyre_road, tyre_mud=tyre_mud, loader=lambda: pair('loader', arms, 512), bucket=bucket, spikes=spikes, blade=lambda: pair('blade', blade, 1024),
             tipper=lambda: pair('tipper', tipper, 1024, True), tank=lambda: pair('tank', tank, 1024, True), plough=lambda: pair('plough', plough), flat=lambda: pair('flat', flat, 1024, True), bale=bale,
             portal=lambda: one('portal', portal, 1024, True), brush=lambda: one('brush', brush, 512))
if __name__ == '__main__':
    for part in sys.argv[1:] or PARTS:
        PARTS[part]()
