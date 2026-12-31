"""The machines that make a road: python art/straat.py [name ...]. Bulldozer, paver, roller and the cart that paints the lines.
Origin on the ground, y ahead, z up. The tracks of the first two are the digger's, the tyres of the last are the game's."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet import *


def rail(points, r=.022, stuff='yellow'):
    pipe(points, r, stuff, 8, 2)


def dozer():
    box((0, -.10, .72), (1.50, 3.0, .50), 'cast', .05, 3)
    # bonnet with a grille, slats and its name
    plate([(.30, .95), (.30, 1.72), (.42, 1.80), (1.70, 1.62), (1.82, 1.48), (1.82, .95)], -.52, .52, 'paint', .05, 4)
    box((0, 1.84, 1.22), (.80, .03, .50), 'black', .02)
    for k in range(7):
        box((0, 1.86, 1.03 + k * .065), (.74, .02, .022), 'worn', .005, 1)
    for s in (1, -1):
        for k in range(4):
            box((s * .525, .50 + k * .10, 1.40), (.02, .05, .30), 'black', .006, 1)
        letters('ARON', (s * .530, 1.38, 1.36), .20, 'white', 'right' if s > 0 else 'left', .008)
        # mudguards over the tracks, steps, the arms that push
        box((s * 1.02, -.30, 1.02), (.62, 2.6, .05), 'paint', .02, 3)
        box((s * 1.02, .98, .955), (.62, .06, .16), 'paint', .02)
        box((s * 1.36, -.35, .62), (.05, .50, .04), 'worn', .008)
        box((s * 1.36, -.35, .86), (.05, .50, .04), 'worn', .008)
        rod((s * 1.42, -.30, .46), (s * 1.42, 2.02, .40), .075, 'paint', 14, .01)
        rod((s * 1.30, -.30, .46), (s * 1.50, -.30, .46), .11, 'steel', 18, .01)
        rod((s * .60, 1.30, 1.30), (s * .70, 1.72, 1.05), .065, 'cast', 14, .008)
        rod((s * .70, 1.72, 1.05), (s * .76, 2.08, .84), .035, 'chrome', 14)
        lamp((s * .40, 1.62, 1.72), (.16, .09))
        lamp((s * .44, .40, 2.56), (.17, .08))
        lamp((s * .44, -1.22, 2.56), (.17, .08), 'lens', -1)
        box((s * .62, -1.62, 1.10), (.14, .03, .08), 'red', .008)
    rod((.30, 1.00, 1.66), (.30, 1.00, 2.34), .055, 'black', 16, .008)
    pipe([(.30, 1.00, 2.32), (.30, 1.00, 2.46), (.30, .90, 2.52)], .042, 'chrome', 12)
    rod((-.26, 1.10, 1.66), (-.26, 1.10, 1.92), .085, 'black', 18, .012)
    cabin((.58, -1.18, .34), (.54, -1.10, .28), 1.16, 2.62, mid=-.30, over=.10)
    beacon(-.30, -.50, 2.76)
    box((0, -1.40, 1.30), (1.30, .42, .72), 'paint', .06, 4)
    # the blade: hollow, with a bright edge, a spill guard and stiff wings
    rows = [[(x, 2.20 + .16 * math.sin(t * math.pi) * -1 + .02, .06 + 1.04 * t) for t in [k / 10 for k in range(11)]] for x in (-1.62, -.8, 0, .8, 1.62)]
    skin(rows, 'paint', .05)
    box((0, 2.235, .11), (3.26, .035, .17), 'steel', .008)
    for s in (1, -1):
        plate([(2.02, .04), (2.40, .04), (2.36, .55), (2.24, 1.12), (2.04, 1.12)], s * 1.60, s * 1.66, 'paint', .012)
        for x in (.45, 1.10):
            box((s * x, 2.03, .56), (.05, .10, .90), 'cast', .01)
    # the ripper behind: three teeth
    box((0, -1.95, .70), (1.7, .16, .20), 'cast', .03)
    for x in (-.65, 0, .65):
        plate([(-1.90, .80), (-2.06, .80), (-2.12, .34), (-1.96, .10), (-1.92, .12), (-1.98, .36)], x - .04, x + .04, 'worn', .01)
    for s in (1, -1):
        rod((s * .42, -1.55, .92), (s * .42, -1.92, .78), .05, 'chrome', 12)


def paver():
    box((0, .05, .66), (1.40, 3.6, .42), 'cast', .05, 3)
    # the hopper before: two wings that slope, full of hot asphalt
    for s in (1, -1):
        skin([[(s * .50, y, .62), (s * 1.10, y, .95), (s * 1.42, y, 1.34)] for y in (.95, 2.45)], 'paint', .05)
        skin([[(s * .42, y0, .60), (s * 1.42, y0 + (.06 if y0 > 2 else 0), 1.34)], [(s * .42, y0, 1.05), (s * 1.42, y0 + (.06 if y0 > 2 else 0), 1.36)]] if False else [[(s * .40, .93, .62), (s * 1.42, .93, .95)], [(s * .40, .93, 1.36), (s * 1.42, .93, 1.36)]], 'paint', .04)
        rod((s * .52, 2.56, .42), (s * .20, 2.56, .42), .11, 'worn', 20, .012)       # it pushes the lorry
        rod((s * .85, 1.7, .70), (s * 1.18, 1.7, 1.00), .045, 'chrome', 12)
        box((s * 1.42, 1.70, 1.36), (.06, 1.52, .05), 'yellow', .01)
    box((0, 2.50, .42), (1.5, .10, .16), 'cast', .02)
    heap(-1.15, 1.15, 1.00, 2.42, .80, .52, 'black', .05, 14)
    box((0, 1.70, .60), (1.0, 1.5, .10), 'worn', .01)
    # the motor behind it, with its name
    box((0, .28, 1.20), (2.0, 1.16, .72), 'paint', .07, 4)
    for s in (1, -1):
        letters('ARON', (s * 1.008, .30, 1.32), .24, 'white', 'right' if s > 0 else 'left', .01)
        for k in range(5):
            box((s * 1.004, .30, 1.00 + k * .045), (.02, .80, .018), 'black', .004, 1)
    rod((.70, .55, 1.54), (.70, .55, 2.05), .05, 'black', 16, .008)
    # where they stand and steer: a deck, two seats, one desk, and a roof on four posts
    box((0, -.78, 1.00), (2.1, 1.0, .08), 'worn', .015)
    box((0, -.36, 1.62), (1.3, .20, .36), 'black', .04, 3, (1, .7))
    for s in (1, -1):
        box((s * .62, -.92, 1.32), (.46, .44, .12), 'seat', .04, 4)
        turned(box((s * .62, -1.14, 1.62), (.44, .11, .50), 'seat', .04, 4), 'X', .12, (s * .62, -1.14, 1.36))
        rod((s * .62, -.92, 1.02), (s * .62, -.92, 1.28), .06, 'black', 12)
        rod((s * 1.00, .55, 1.50), (s * .98, .50, 2.62), .035, 'black', 10)
        rod((s * 1.00, -1.25, 1.02), (s * .98, -1.20, 2.62), .035, 'black', 10)
        rail([(s * 1.05, -1.24, 1.55), (s * 1.05, -.30, 1.55)])
        lamp((s * .80, .82, 2.60), (.17, .08))
        lamp((s * .80, -1.52, 2.60), (.17, .08), 'lens', -1)
        # the arms that pull the screed
        plate([(.60, .52), (.60, .70), (-1.90, .56), (-2.20, .46), (-2.20, .32), (-1.90, .36)], s * 1.12, s * 1.20, 'paint', .015)
        rod((s * .92, -1.30, 1.05), (s * .92, -1.95, .62), .04, 'chrome', 12)
    ring = [(.62 + math.sin(TAU * k / 20) * .17, -.55 - math.cos(TAU * k / 20) * .07, 1.80 + math.cos(TAU * k / 20) * .13) for k in range(21)]
    pipe(ring, .014, 'black', 6, 1)
    box((0, -.35, 2.68), (2.2, 2.1, .11), 'paint', .05, 4, (.95, .95))
    beacon(-.70, -.30, 2.73)
    # the screw that spreads it, and the hot screed, wider than the machine
    rod((-1.35, -1.72, .32), (1.35, -1.72, .32), .045, 'worn', 12)
    pipe([(-1.35 + 2.7 * k / 80, -1.72 + math.sin(k * .75) * .13, .32 + math.cos(k * .75) * .13) for k in range(81)], .022, 'worn', 6, 0)
    box((0, -2.18, .34), (2.95, .56, .36), 'paint', .04, 3)
    box((0, -2.18, .13), (2.95, .60, .08), 'steel', .01)
    box((0, -2.52, .22), (2.95, .22, .035), 'worn', .008)
    for s in (1, -1):
        box((s * 1.50, -2.18, .33), (.05, .74, .52), 'yellow', .012)
        rail([(s * 1.38, -2.18, .52), (s * 1.38, -2.18, 1.02), (s * .90, -2.18, 1.02), (s * .90, -2.18, .52)], .018)
    letters('HEET', (0, -2.468, .40), .13, 'yellow', 'behind', .008)


def roller():
    # one frame before, one behind, a joint between
    for s in (1, -1):
        plate([(.50, .92), (2.30, .92), (2.30, .72), (1.70, .56), (1.38, .56), (.60, .66)], s * .90 - .04, s * .90 + .04, 'paint', .015)
        plate([(-.50, .92), (-2.30, .92), (-2.30, .72), (-1.70, .56), (-1.38, .56), (-.60, .66)], s * .90 - .04, s * .90 + .04, 'paint', .015)
        for y in (1.50, -1.50):
            rod((s * .86, y, .60), (s * .98, y, .60), .15, 'cast', 20, .012)
            bolts(s * .98, .10, 6, .016, 'steel', s)
            for o in bpy.context.scene.objects[-6:]:
                moved(o, (0, y, .60))
        lamp((s * .62, 2.24, 1.14), (.17, .09))
        box((s * .66, -2.28, 1.12), (.15, .03, .08), 'red', .008)
        letters('ARON', (s * .945, -1.50, 1.22), .22, 'white', 'right' if s > 0 else 'left', .008)
        rail([(s * .80, 1.95, 1.45), (s * .80, 1.95, 1.78), (s * .80, 1.00, 1.78), (s * .80, 1.00, 1.45)], .02)
    box((0, 1.38, 1.18), (1.76, 1.75, .56), 'paint', .09, 4, (.96, .94))
    box((0, 2.275, 1.16), (1.1, .03, .30), 'black', .02)
    box((0, -1.50, 1.18), (1.86, 1.55, .56), 'paint', .09, 4, (.96, .94))
    for k in range(6):
        box((0, -1.84 + k * .13, 1.475), (1.2, .055, .02), 'black', .005, 1)
    rod((-.60, -1.25, 1.44), (-.60, -1.25, 1.86), .045, 'chrome', 14, .006)
    box((0, 0, .80), (.60, 1.1, .34), 'cast', .05)
    rod((0, .28, .55), (0, .28, 1.02), .12, 'steel', 20, .012)
    # bars that scrape, and water that keeps the drum from sticking
    for y, w in ((2.18, 1), (-2.18, -1)):
        box((0, y, .56), (1.62, .04, .12), 'worn', .008)
        rod((-.80, y - w * .12, 1.0 - .13), (.80, y - w * .12, .87), .02, 'black', 8)
    # a deck with a seat, a wheel and a roof
    box((0, .02, 1.02), (1.80, 1.25, .08), 'worn', .015)
    box((0, -.30, 1.26), (.44, .40, .36), 'black', .05, 3, (.85, .85))
    box((0, -.30, 1.49), (.54, .50, .13), 'seat', .05, 4)
    turned(box((0, -.54, 1.80), (.50, .12, .54), 'seat', .05, 4), 'X', .12, (0, -.54, 1.52))
    box((0, .46, 1.40), (.62, .22, .70), 'black', .05, 3, (.8, .7))
    pipe([(math.sin(TAU * k / 20) * .20, .30 - math.cos(TAU * k / 20) * .09, 1.86 + math.cos(TAU * k / 20) * .16) for k in range(21)], .015, 'black', 6, 1)
    for s in (1, -1):
        rod((s * .86, .60, 1.05), (s * .82, .56, 2.62), .035, 'black', 10)
        rod((s * .86, -.62, 1.05), (s * .82, -.60, 2.62), .035, 'black', 10)
        rail([(s * .86, -.60, 1.55), (s * .86, .58, 1.55)])
    box((0, -.02, 2.68), (1.95, 1.65, .11), 'paint', .05, 4, (.95, .95))
    beacon(-.55, 0, 2.73)


def drum():
    """The bright roll: radius 0.60, 1.66 wide, its axle along x, its middle at the origin."""
    lathe([(-.83, .30), (-.83, .55), (-.80, .595), (-.78, .60), (.78, .60), (.80, .595), (.83, .55), (.83, .30)], 'steel', 56)
    for s in (1, -1):
        lathe([(s * .80, .54), (s * .72, .50), (s * .70, .12), (s * .84, .10), (s * .84, .001)][::s], 'cast', 40)
        for k in range(5):
            a = TAU * k / 5
            box((s * .735, math.cos(a) * .32, math.sin(a) * .32), (.03, .13, .13), 'yellow', .01)
    # clods of asphalt that stuck to it, so that one sees it turn
    for k in range(7):
        a = k * 2.4
        box((-.6 + .2 * k, math.cos(a) * .598, math.sin(a) * .598), (.10, .06, .06), 'black', .01)


def liner():
    box((0, 0, .60), (.90, 3.5, .18), 'cast', .03)
    # a nose, a seat in the open, a wheel
    box((0, 1.42, .92), (1.28, .86, .52), 'paint', .10, 5, (.88, .84), (0, -.04))
    box((0, 1.86, .84), (.80, .03, .22), 'black', .02)
    box((0, 1.90, .52), (1.42, .12, .18), 'cast', .03)
    for s in (1, -1):
        lamp((s * .46, 1.86, 1.02), (.18, .11))
        skin([[(s * .52, 1.12 + math.cos(a) * .47, .40 + math.sin(a) * .47), (s * .86, 1.12 + math.cos(a) * .47, .40 + math.sin(a) * .47)] for a in [math.pi * k / 14 for k in range(15)]], 'paint', .03)
        skin([[(s * .52, -1.10 + math.cos(a) * .47, .40 + math.sin(a) * .47), (s * .86, -1.10 + math.cos(a) * .47, .40 + math.sin(a) * .47)] for a in [math.pi * k / 14 for k in range(15)]], 'paint', .03)
        box((s * .56, .22, .64), (.42, .90, .05), 'worn', .01)
        rod((s * .60, .80, .66), (s * .58, .66, 2.05), .03, 'black', 10)
        rod((s * .60, -.28, .66), (s * .58, -.26, 2.05), .03, 'black', 10)
        letters('ARON', (s * .640, 1.40, .96), .17, 'white', 'right' if s > 0 else 'left', .008)
    box((0, .10, .84), (.48, .46, .30), 'black', .05, 3)
    box((0, .10, 1.03), (.56, .52, .13), 'seat', .05, 4)
    turned(box((0, -.16, 1.34), (.52, .12, .52), 'seat', .05, 4), 'X', .12, (0, -.16, 1.06))
    rod((0, .98, 1.02), (0, .66, 1.36), .03, 'black', 10)
    pipe([(math.sin(TAU * k / 20) * .19, .64 - math.cos(TAU * k / 20) * .09, 1.38 + math.cos(TAU * k / 20) * .15) for k in range(21)], .014, 'black', 6, 1)
    box((0, .20, 2.10), (1.40, 1.24, .09), 'paint', .04, 4, (.95, .95))
    beacon(0, .30, 2.14)
    # two drums of paint, white and yellow, with a pump between
    for s, stuff in ((1, 'white'), (-1, 'yellow')):
        rod((s * .36, -.80, .70), (s * .36, -.80, 1.52), .30, stuff, 30, .02)
        for z in (.90, 1.12, 1.34):
            rod((s * .36, -.80, z), (s * .36, -.80, z + .03), .312, stuff, 30, .008)
        rod((s * .36, -.80, 1.52), (s * .36, -.80, 1.55), .24, 'cast', 24, .008)
        pipe([(s * .36, -.60, 1.56), (s * .34, -.70, 1.80), (s * .24, -1.30, 1.70), (s * .22, -1.60, .90), (s * .20, -1.72, .36)], .020, 'black', 8)
        # cones that wait
        for k in range(3):
            rod((s * .48, -1.52, .72 + k * .09), (s * .48, -1.52, 1.10 + k * .09), .13, 'orange', 18, 0, .025)
            rod((s * .48, -1.52, .84 + k * .09), (s * .48, -1.52, .93 + k * .09), .098, 'white', 18, 0, .078)
    box((0, -1.50, .69), (1.36, .62, .05), 'worn', .01)
    # the spray heads close to the ground, between shields
    box((0, -1.76, .40), (.70, .10, .10), 'cast', .015)
    for x in (-.20, .20):
        rod((x, -1.76, .38), (x, -1.76, .16), .035, 'steel', 12, .004, .018)
        for s in (1, -1):
            box((x + s * .09, -1.76, .20), (.012, .30, .26), 'worn', .004)
    # the board with an arrow of lamps, which says: go round me
    rod((0, -1.84, .66), (0, -1.84, 1.70), .035, 'black', 10)
    box((0, -1.88, 1.86), (1.30, .06, .92), 'black', .03)
    for x, z in [(-.42, 0), (-.28, .14), (-.28, -.14), (-.14, .28), (-.14, -.28), (-.2, 0), (.02, 0), (.24, 0), (.46, 0)]:
        a = (x, -1.905, 1.86 + z)
        rod(a, (a[0], a[1] - .03, a[2]), .050, 'amber', 16, .006)
    for s in (1, -1):
        box((s * .60, -1.86, .60), (.14, .03, .08), 'red', .008)


ALL = {n: (lambda n=n, f=f: trio(n, f, 512, True, 256)) for n, f in dict(dozer=dozer, paver=paver, roller=roller, liner=liner).items()}
ALL['drum'] = lambda: trio('drum', drum, 256, False, 128)
if __name__ == '__main__':
    crew(ALL, __file__)
