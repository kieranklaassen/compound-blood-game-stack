"""What doesn't go on a road: python art/wonders.py [name ...]. Origin on the ground, y ahead, as in fleet.py.

train      a small steam engine; its wheels, the rod between them and the wagon for animals are files of their own
heli       a helicopter; the blades and the small ones at its tail turn, so they are files of their own
boat       a tug with a landing net; it floats with 1.0 m of the model under water
trailer    what the boat and the rocket stand on in the workshop
rocket     lies along y, its axis at 1.35 m
hen_rocket what the hens built: a barrel, a funnel and planks
mini       a car for one animal"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet import *

along = lambda thing, at=(0, 0, 0): moved(turned(thing, 'Z', math.pi / 2), at)      # a lathe's axis from x to y
upright = lambda thing, at=(0, 0, 0): moved(turned(thing, 'Y', -math.pi / 2), at)   # and from x to z


def ring(at, wide, thick, stuff, axis='x', n=22):
    prof = [(math.cos(TAU * k / 8) * thick, wide + math.sin(TAU * k / 8) * thick) for k in range(9)]
    t = lathe(prof, stuff, n, 80)
    return moved(t, at) if axis == 'x' else along(t, at) if axis == 'y' else upright(t, at)


# ---- the steam engine

AXLES = (1.55, .45, -.65, -1.75)

def train():
    box((0, -.05, .98), (1.30, 5.3, .22), 'black', .02)
    box((0, -.05, 1.13), (2.02, 4.7, .06), 'cast', .015)
    both(box((1.0, -.05, 1.10), (.03, 4.7, .13), 'red', .008))
    rod((0, -.85, 1.84), (0, 2.25, 1.84), .64, 'paint', 32, .02)
    rod((0, 2.25, 1.84), (0, 2.78, 1.84), .67, 'black', 32, .04)
    rod((0, 2.78, 1.84), (0, 2.84, 1.84), .50, 'cast', 28, .03)
    rod((0, 2.83, 1.84), (0, 2.92, 1.84), .06, 'chrome', 14, .01)
    box((0, 2.90, 1.84), (.44, .03, .05), 'chrome', .01)
    for y in (-.5, .28, 1.06, 1.84):
        rod((0, y - .025, 1.84), (0, y + .025, 1.84), .655, 'yellow', 32)
    # chimney, domes, whistle
    rod((0, 2.50, 2.44), (0, 2.50, 3.02), .17, 'black', 22, .01, .25)
    rod((0, 2.50, 3.00), (0, 2.50, 3.08), .285, 'yellow', 24, .015)
    rod((0, 1.45, 2.40), (0, 1.45, 2.80), .27, 'yellow', 24, .12)
    rod((0, .62, 2.40), (0, .62, 2.70), .22, 'paint', 22, .09)
    rod((.22, .05, 2.35), (.22, .05, 2.78), .035, 'chrome', 10, .01)
    rod((.22, .05, 2.66), (.22, .05, 2.80), .055, 'chrome', 12, .015)
    both(pipe([(.62, -.8, 2.10), (.66, .2, 2.10), (.66, 2.2, 2.10)], .022, 'chrome', 8, 1))
    # the cab
    both(box((.94, -1.60, 1.62), (.06, 1.50, .96), 'paint', .02))
    both(box((.94, -2.28, 2.36), (.06, .14, .60), 'paint', .015))
    both(box((.94, -.92, 2.36), (.06, .14, .60), 'paint', .015))
    box((0, -.86, 1.90), (1.84, .06, 1.50), 'paint', .02)
    for s in (1, -1):
        rod((s * .70, -.84, 2.36), (s * .70, -.80, 2.36), .15, 'yellow', 20, .01)
        rod((s * .70, -.81, 2.36), (s * .70, -.785, 2.36), .12, 'window', 20)
        letters('ARON', (s * .972, -1.60, 1.66), .22, 'yellow', 'right' if s > 0 else 'left', .012)
        for z in (1.22, 2.02):
            box((s * .975, -1.60, z), (.015, 1.36, .03), 'yellow', .003, 1)
    arch_ = [(math.sin(a) * 1.10, 2.32 + math.cos(a) * .62) for a in [-1.15 + 2.3 * k / 12 for k in range(13)]]
    skin([[(x, y, z) for x, z in arch_] for y in (-.70, -2.50)], 'black', .06)
    # coal behind it
    box((0, -2.56, 1.58), (1.72, .52, .86), 'paint', .03)
    heap(-.78, .78, -2.80, -2.32, 1.98, .26, 'black', .05, 9)
    # cylinders, buffers, what pushes cows off the track
    for s in (1, -1):
        rod((s * .84, 2.05, .78), (s * .84, 2.72, .78), .20, 'paint', 20, .02)
        rod((s * .84, 2.70, .78), (s * .84, 2.76, .78), .13, 'yellow', 18, .01)
        rod((s * .62, 2.70, 1.02), (s * .62, 3.00, 1.02), .07, 'cast', 12)
        rod((s * .62, 2.98, 1.02), (s * .62, 3.05, 1.02), .17, 'steel', 20, .015)
    box((0, 2.68, 1.02), (1.90, .10, .30), 'red', .015)
    for k in range(9):
        x = -.80 + k * .20
        rod((x * .95, 2.76, .80), (x * .55, 3.42, .14), .028, 'red', 6)
    pipe([(-.80, 2.78, .20), (0, 3.44, .12), (.80, 2.78, .20)], .035, 'red', 8, 1)
    # a lamp on its forehead
    box((0, 2.80, 2.60), (.24, .16, .06), 'black', .01)
    rod((0, 2.66, 2.76), (0, 2.90, 2.76), .16, 'black', 20, .02)
    rod((0, 2.89, 2.76), (0, 2.925, 2.76), .135, 'lens', 20, .01)
    rod((0, -2.80, .98), (0, -3.02, .98), .05, 'cast', 8)


def train_wheels():
    """One axle with both its wheels, about its own middle."""
    rod((-.72, 0, 0), (.72, 0, 0), .06, 'cast', 10)
    for s in (1, -1):
        moved(lathe([(-.05, .40), (-.05, .52), (.03, .52), (.05, .57), (.07, .57), (.07, .40), (-.05, .40)] if s < 0 else [(-.07, .40), (-.07, .57), (-.05, .57), (-.03, .52), (.05, .52), (.05, .40), (-.07, .40)], 'steel', 28), (s * .72, 0, 0))
        rod((s * .66, 0, 0), (s * .80, 0, 0), .11, 'red', 14, .01)
        for k in range(10):
            a = TAU * k / 10
            rod((s * .72, math.cos(a) * .08, math.sin(a) * .08), (s * .72, math.cos(a) * .43, math.sin(a) * .43), .030, 'red', 5)
        box((s * .73, 0, -.27), (.05, .44, .20), 'red', .03)
        rod((s * .74, 0, .22), (s * .90, 0, .22), .045, 'chrome', 10, .006)


def train_rod():
    """The bars between the wheels, about the middle of the first axle. They go round, and always lie level."""
    for s in (1, -1):
        box((s * .87, (AXLES[3] - AXLES[0]) / 2, 0), (.045, AXLES[0] - AXLES[3], .09), 'steel', .01)
        for y in AXLES:
            rod((s * .84, y - AXLES[0], 0), (s * .91, y - AXLES[0], 0), .085, 'chrome', 14, .008)


def train_wagon():
    """Its hook lies in the origin, at the height of the ground."""
    m = -2.35
    rod((0, .02, .98), (0, -.42, .98), .04, 'cast', 8)
    box((0, m, .98), (1.90, 3.90, .16), 'paint', .02)
    box((0, m, 1.08), (1.80, 3.80, .05), 'plank', .01)
    for s in (1, -1):
        for z in (1.28, 1.54, 1.80):
            box((s * .93, m, z), (.05, 3.86, .17), 'plank', .012, 1)
            box((0, m + s * 1.92, z), (1.86, .05, .17), 'plank', .012, 1)
        for y in (-1.92, -.64, .64, 1.92):
            box((s * .975, m + y, 1.50), (.05, .10, .90), 'paint', .01)
        letters('BOE', (s * .99, m, 1.44), .34, 'white', 'right' if s > 0 else 'left', .012)
        for y in (-1.95, 1.95):
            rod((s * .62, m + y, 1.00), (s * .62, m + y * 1.06, 1.00), .13, 'steel', 14, .01)
    heap(-.86, .86, m - 1.84, m + 1.84, 1.10, .12, 'straw', .05, 10)


# ---- the helicopter

def heli():
    back = [(-1.95, .15, 1.50, 1.92), (-1.35, .48, .98, 2.20), (-.60, .80, .66, 2.36), (.20, .88, .56, 2.40), (.72, .86, .55, 2.36)]
    skin([hoop(y, w, lo, hi, min(w, .34), belly=.06) for y, w, lo, hi in back], 'paint', .012, angle=60, caps=True)
    skin([hoop(y, w, lo, hi, min(w, .30), belly=.05) for y, w, lo, hi in [(.70, .86, .55, 1.26), (1.30, .80, .58, 1.24), (1.80, .58, .70, 1.18), (2.12, .22, .88, 1.10)]], 'paint', .012, angle=60, caps=True)
    skin([hoop(y, w, lo, hi, min(w, .34), belly=.0) for y, w, lo, hi in [(.74, .84, 1.20, 2.34), (1.20, .80, 1.20, 2.20), (1.65, .62, 1.17, 1.88), (1.98, .36, 1.12, 1.50), (2.10, .18, 1.08, 1.22)]], 'window', .0, angle=60, caps=True)
    pipe([(0, .74, 2.375), (0, 1.22, 2.235), (0, 1.67, 1.905), (0, 2.0, 1.52), (0, 2.13, 1.16)], .028, 'white', 8, 2)
    pipe([(.86, .74, 1.24), (.82, 1.30, 1.23), (.60, 1.80, 1.19), (0, 2.15, 1.12), (-.60, 1.80, 1.19), (-.82, 1.30, 1.23), (-.86, .74, 1.24)], .030, 'white', 8, 2)
    for s in (1, -1):
        box((s * .918, .12, 1.72), (.05, .92, .66), 'window', .05, 3)
        box((s * .845, -.74, 1.74), (.10, .44, .48), 'window', .05, 3)
        box((s * .950, .12, 1.10), (.02, 1.00, .10), 'white', .006, 1)
        box((s * .955, -.26, 1.30), (.03, .16, .04), 'chrome', .008)
        letters('ARON', (s * .932, .12, .86), .17, 'white', 'right' if s > 0 else 'left', .012)
        # skids
        pipe([(s * .92, 2.10, .34), (s * .92, 1.72, .07), (s * .92, 1.2, .06), (s * .92, -1.35, .06)], .050, 'steel', 10, 2)
        for y in (.95, -.65):
            pipe([(s * .30, y, .62), (s * .66, y, .46), (s * .92, y, .08)], .038, 'steel', 8, 2)
    # tail
    rod((0, -1.60, 1.76), (0, -4.60, 2.08), .27, 'paint', 18, .01, .11)
    for y, r in ((-2.5, .236), (-3.5, .184)):
        rod((0, y, 1.76 + (-1.6 - y) * .107), (0, y - .22, 1.76 + (-1.38 - y) * .107), r, 'white', 18)
    plate([(-4.20, 2.06), (-4.72, 2.92), (-4.98, 2.92), (-4.86, 2.10), (-4.70, 1.52), (-4.50, 1.52)], -.035, .035, 'paint', .015)
    plate([(-4.60, 2.72), (-4.72, 2.92), (-4.98, 2.92), (-4.95, 2.72)], -.040, .040, 'white', .005)
    box((0, -3.70, 1.98), (1.70, .34, .045), 'paint', .015)
    both(box((.85, -3.72, 2.02), (.04, .42, .34), 'white', .015))
    rod((0, -4.70, 2.30), (.17, -4.70, 2.30), .05, 'cast', 10)
    # its motor, and the mast
    box((0, -.46, 2.50), (.78, 1.50, .34), 'paint', .10, 3, (.7, .8))
    both(rod((.26, -1.0, 2.50), (.30, -1.42, 2.54), .09, 'chrome', 14, .01))
    both(box((.395, -.30, 2.46), (.02, .5, .16), 'black', .02))
    rod((0, 0, 2.55), (0, 0, 2.90), .065, 'cast', 14)
    rod((0, 0, 2.64), (0, 0, 2.70), .15, 'steel', 16, .01)
    # hook, lamp
    rod((0, .1, .58), (0, .1, .42), .10, 'black', 14, .02)
    rod((0, 1.45, .58), (0, 1.52, .44), .13, 'lens', 18, .02)
    rod((0, -4.96, 2.86), (0, -5.03, 2.86), .05, 'red', 12, .01)


def heli_rotor():
    rod((0, 0, -.08), (0, 0, .10), .13, 'chrome', 18, .03)
    for s in (1, -1):
        rod((0, s * .08, 0), (0, s * .55, 0), .05, 'steel', 10)
        box((0, s * 1.80, 0), (.24, 2.60, .035), 'black', .012, 1)
        box((0, s * 2.92, 0), (.245, .24, .040), 'yellow', .008, 1)
        box((0, s * 3.10, 0), (.24, .14, .035), 'red', .008, 1)


def heli_tail():
    """Turns about x."""
    rod((-.04, 0, 0), (.05, 0, 0), .06, 'chrome', 12, .01)
    for s in (1, -1):
        box((0, 0, s * .30), (.025, .10, .50), 'black', .008, 1)
        box((0, 0, s * .52), (.028, .10, .08), 'yellow', .006, 1)


# ---- the tug

def boat():
    spots = [(-2.60, .86, .80, 1.50), (-1.80, 1.06, .52, 1.44), (0, 1.16, .42, 1.46), (1.30, 1.02, .44, 1.62), (2.20, .62, .58, 1.86), (2.75, .20, .90, 2.06), (2.92, .03, 1.30, 2.12)]
    rows = lambda up: [[(-w, y, hi), (-w * .97, y, lo + (hi - lo) * .5), (-w * .72, y, lo + .14), (0, y, lo), (w * .72, y, lo + .14), (w * .97, y, lo + (hi - lo) * .5), (w, y, hi)] for y, w, lo, hi in spots]
    skin(rows(0), 'paint', .03, angle=50, caps=True)
    skin([[(-w * .955, y, 1.02), (-w * .73, y + .001, lo + .13), (0, y, lo - .012), (w * .73, y + .001, lo + .13), (w * .955, y, 1.02)] for y, w, lo, hi in spots[:5]], 'red', .05, angle=50)
    skin([[(-w * .96, y, hi - .12), (0, y, hi - .08), (w * .96, y, hi - .12)] for y, w, lo, hi in spots[:6]], 'plank', .02)
    both(pipe([(w + .02, y, hi) for y, w, lo, hi in spots], .065, 'rubber', 10, 2))
    pipe([(-.88, -2.63, 1.50), (.88, -2.63, 1.50)], .065, 'rubber', 10, 0)
    both(pipe([(w + .02, y, hi - .22) for y, w, lo, hi in spots[:6]], .022, 'white', 8, 2))
    for s in (1, -1):
        for y, w in ((-1.55, 1.10), (-.35, 1.17), (.85, 1.12)):
            ring((s * (w + .07), y, 1.16), .19, .075, 'rubber')
            rod((s * (w + .02), y, 1.34), (s * w, y, 1.52), .015, 'hose', 6)
        letters('LITTLE A', (s * 1.02, 1.62, 1.52), .13, 'white', 'right' if s > 0 else 'left', .05)
    # the wheelhouse
    box((0, .10, 1.86), (1.30, 1.60, .86), 'white', .05, 3)
    box((0, .16, 2.46), (1.16, 1.24, .48), 'white', .04, 3)
    box((0, .795, 2.48), (.98, .03, .32), 'window', .02)
    both(box((.585, .16, 2.48), (.03, .94, .32), 'window', .02))
    box((0, .12, 2.76), (1.42, 1.62, .10), 'paint', .035, 3)
    for s in (1, -1):
        rod((s * .655, .42, 1.90), (s * .672, .42, 1.90), .15, 'chrome', 18, .008)
        rod((s * .665, .42, 1.90), (s * .682, .42, 1.90), .115, 'window', 18)
        ring((s * .68, -.28, 1.92), .17, .055, 'orange')
        for a in range(4):
            box((s * .69, -.28 + math.cos(a * TAU / 4 + .78) * .17, 1.92 + math.sin(a * TAU / 4 + .78) * .17), (.125, .06, .06), 'white', .015, 1)
    # funnel, mast, lamps
    rod((0, -1.00, 1.45), (0, -1.06, 2.76), .21, 'paint', 22, .01, .19)
    rod((0, -1.045, 2.42), (0, -1.052, 2.56), .205, 'white', 22)
    rod((0, -1.055, 2.64), (0, -1.065, 2.84), .205, 'black', 22, .01)
    rod((0, .55, 2.78), (0, .55, 3.22), .025, 'steel', 8)
    rod((0, .55, 3.20), (0, .55, 3.30), .055, 'amber', 12, .015)
    rod((0, .82, 2.90), (0, .96, 2.90), .11, 'lens', 18, .015)
    # winch, bollards, the arch that carries the net
    rod((-.34, -1.72, 1.52), (.34, -1.72, 1.52), .15, 'hose', 18, .01)
    both(rod((.36, -1.72, 1.52), (.42, -1.72, 1.52), .22, 'yellow', 18, .01))
    both(rod((.70, 1.75, 1.60), (.70, 1.75, 1.92), .06, 'cast', 12, .015))
    pipe([(-.80, -2.35, 1.40), (-.72, -2.45, 2.30), (.72, -2.45, 2.30), (.80, -2.35, 1.40)], .05, 'yellow', 10, 2)
    # the anchor at its bow
    rod((.0, 2.36, 1.98), (.0, 2.36, 2.24), .04, 'cast', 8)
    # rudder and shaft
    box((0, -2.72, .82), (.05, .34, .56), 'cast', .015)
    rod((0, -2.3, .66), (0, -2.52, .66), .05, 'steel', 10)


def boat_net():
    """The landing net at its side, turned about its shaft: origin where it is held."""
    rod((0, 0, 0), (1.05, 0, 0), .03, 'yellow', 8)
    ring((1.52, 0, 0), .46, .030, 'steel', 'z', 20)
    for k in range(8):
        a = TAU * k / 8
        pipe([(1.52 + math.cos(a) * .46, math.sin(a) * .46, 0), (1.52 + math.cos(a) * .36, math.sin(a) * .36, -.30), (1.52, 0, -.46)], .010, 'white', 4, 1)
    ring((1.52, 0, -.24), .40, .008, 'white', 'z', 16)


def trailer():
    both(box((.62, -.10, .30), (.09, 4.60, .11), 'cast', .015))
    for y in (-2.2, -1.0, .8, 2.05):
        box((0, y, .30), (1.30, .09, .09), 'cast', .012)
    both(pipe([(.62, 2.15, .30), (.10, 3.10, .32), (.03, 3.40, .36)], .045, 'cast', 8, 1))
    rod((0, 3.30, .36), (0, 3.52, .36), .06, 'steel', 12, .02)
    rod((0, 2.95, .02), (0, 2.95, .50), .035, 'steel', 8)
    for y in (-1.45, 1.25):
        both(box((.42, y, .43), (.36, .20, .12), 'rubber', .03, 2, (1, 1), (.10, 0)))
        both(box((.70, y, .50), (.06, .16, .34), 'plank', .015))
    rod((-1.0, -.35, .36), (1.0, -.35, .36), .04, 'steel', 8)
    both(box((1.02, -2.30, .40), (.30, .04, .12), 'red', .01))


# ---- the rocket

def rocket():
    axis = (0, 0, 1.35)
    along(lathe([(-1.95, .50), (-1.70, .62), (-1.10, .78), (0, .86), (.90, .80), (1.55, .64), (1.80, .55)], 'paint', 36, 60), axis)
    along(lathe([(1.79, .57), (1.90, .52), (2.40, .33), (2.85, .13), (2.98, .05), (3.02, .0)], 'red', 32, 60), axis)
    rod((0, 3.0, 1.35), (0, 3.28, 1.35), .018, 'steel', 8)
    rod((0, 3.26, 1.35), (0, 3.34, 1.35), .045, 'amber', 12, .015)
    for y, r in ((-1.52, .70), (1.62, .625)):
        along(lathe([(-.05, r - .02), (-.05, r), (.05, r), (.05, r - .02)], 'chrome', 32), (0, y, 1.35))
    # a chequered band
    for k in range(20):
        a = TAU * (k + .5) / 20
        for n in range(2):
            t = box((0, -.86 + n * .16, 1.35 + (.832 if n == 0 else .848)), (.265, .16, .02), 'black' if (k + n) % 2 else 'white', .002, 1)
            turned(t, 'Y', a, axis)
    along(lathe([(-2.38, .44), (-2.30, .46), (-2.10, .34), (-1.94, .30)], 'cast', 26), axis)
    along(lathe([(-2.36, .40), (-2.10, .28), (-2.02, .02)], 'black', 26), axis)
    for k in range(3):
        a = TAU * k / 3
        f = plate([(-.95, 2.12), (-1.55, 2.62), (-2.10, 2.78), (-2.62, 2.74), (-2.48, 2.44), (-2.10, 2.14), (-1.86, 1.86)], -.05, .05, 'red', .025, 3)
        turned(f, 'Y', a, axis)
        f = plate([(-2.05, 2.62), (-2.14, 2.77), (-2.60, 2.73), (-2.55, 2.60)], -.056, .056, 'white', .01, 1)
        turned(f, 'Y', a, axis)
    # portholes, and ARON along its side
    for a in (0, TAU / 4, -TAU / 4):
        for y, r in ((.62, .23), ):
            t = [rod((0, y, 2.14), (0, y, 2.20), r, 'chrome', 24, .015), rod((0, y, 2.17), (0, y, 2.215), r - .055, 'window', 24, .01)]
            t += [rod((math.cos(TAU * k / 8) * (r - .025), y + math.sin(TAU * k / 8) * (r - .025), 2.19), (math.cos(TAU * k / 8) * (r - .025), y + math.sin(TAU * k / 8) * (r - .025), 2.21), .014, 'steel', 6) for k in range(8)]
            for x in t: turned(x, 'Y', a, axis)
    for s in (1, -1):
        letters('ARON', (s * .845, -.20, 1.28), .26, 'red', 'right' if s > 0 else 'left', .03)


def hen_rocket():
    """Stands on its fins, z up."""
    upright(lathe([(.34, .30), (.60, .37), (.95, .40), (1.30, .37), (1.55, .30)], 'plank', 16, 20))
    for z, r in ((.48, .35), (.80, .395), (1.12, .395), (1.42, .35)):
        upright(lathe([(-.025, r), (-.025, r + .015), (.025, r + .015), (.025, r)], 'cast', 24), (0, 0, z))
    upright(lathe([(1.54, .40), (1.62, .36), (1.90, .08), (2.12, .05)], 'steel', 24, 40))
    ring((0, 0, 1.55), .38, .025, 'red', 'z')
    for k in range(3):
        f = plate([(.28, .72), (.70, .30), (.72, 0), (.56, 0), (.30, .30)], -.03, .03, 'orange', .008)
        turned(f, 'Z', TAU * k / 3 + .5)
    upright(lathe([(.14, .24), (.36, .17), (.36, .02)], 'chrome', 20))
    # a round hole to look out of, an alarm clock, and tape
    rod((0, .36, 1.12), (0, .425, 1.12), .15, 'yellow', 20, .015)
    rod((0, .40, 1.12), (0, .432, 1.12), .11, 'window', 20)
    rod((.33, .12, .80), (.44, .16, .80), .10, 'red', 16, .015)
    rod((.44, .16, .80), (.450, .163, .80), .08, 'white', 16)
    for a in (.4, -.35):
        t = box((0, .385, .66), (.36, .02, .06), 'straw', .004, 1)
        turned(t, 'Y', a, (0, .385, .66))
    pipe([(-.36, .05, 1.35), (-.50, .05, 1.45), (-.50, .05, 1.85)], .025, 'chrome', 8, 2)


# ---- a car for one animal

def mini():
    box((0, .02, .40), (1.04, 1.90, .28), 'paint', .11, 3)
    box((0, .66, .58), (.88, .62, .22), 'paint', .09, 3, (.88, .9))
    box((0, -.72, .60), (.92, .44, .26), 'paint', .09, 3, (.88, .85))
    both(box((.46, .0, .56), (.10, .98, .16), 'paint', .04, 3))
    box((0, .0, .50), (.80, .92, .08), 'black', .02)
    box((0, -.30, .60), (.62, .36, .12), 'seat', .04, 3)
    turned(box((0, -.47, .80), (.60, .10, .34), 'seat', .04, 3), 'X', .15, (0, -.47, .66))
    pipe([(-.42, .34, .66), (-.36, .26, .98), (.36, .26, .98), (.42, .34, .66)], .022, 'chrome', 8, 2)
    ring((0, .10, .82), .13, .014, 'black', 'y', 16)
    rod((0, .12, .82), (0, .34, .66), .015, 'black', 6)
    both(rod((.31, .93, .50), (.31, .985, .50), .10, 'chrome', 16, .015))
    both(rod((.31, .97, .50), (.31, .995, .50), .075, 'lens', 16, .008))
    both(box((.36, -.94, .50), (.12, .04, .08), 'red', .01))
    for y in (.98, -.97):
        box((0, y, .30), (1.0, .06, .09), 'chrome', .025)
    box((0, .975, .43), (.30, .03, .10), 'black', .01)
    for y in (.58, -.58):
        for s in (1, -1):
            moved(lathe([(-.09, .10), (-.09, .19), (-.06, .22), (.06, .22), (.09, .19), (.09, .10)], 'rubber', 18), (s * .50, y, .22))
            rod((s * .50, y, .22), (s * .60, y, .22), .11, 'chrome', 14, .02)
    # a key to wind it up
    rod((0, -.98, .62), (0, -1.12, .62), .025, 'yellow', 8)
    both(ring((.08, -1.16, .62), .065, .022, 'yellow', 'y', 12))


ALL = dict(
    train=lambda: trio('train', train, 512, True, 256), train_wheels=lambda: trio('train_wheels', train_wheels, 128, False), train_rod=lambda: trio('train_rod', train_rod, 128, False),
    train_wagon=lambda: trio('train_wagon', train_wagon, 256, False, 128),
    heli=lambda: trio('heli', heli, 256, True, 256), heli_rotor=lambda: trio('heli_rotor', heli_rotor, 128, False), heli_tail=lambda: trio('heli_tail', heli_tail, 128, False),
    boat=lambda: trio('boat', boat, 512, True, 256), boat_net=lambda: trio('boat_net', boat_net, 128, False), trailer=lambda: trio('trailer', trailer, 256, False),
    rocket=lambda: trio('rocket', rocket, 256, True, 256), hen_rocket=lambda: trio('hen_rocket', hen_rocket, 256, False), mini=lambda: trio('mini', mini, 256, True, 128))

if __name__ == '__main__':
    crew(ALL, __file__)
