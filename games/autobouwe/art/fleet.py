"""The other vehicles: python art/fleet.py [name ...]. Each has its origin on the ground, y ahead.

little    Little E, a small tractor with a face (the eyes are the game's own, so that they can look at you)
ck        a compact tractor with a roll bar, by the measures of the CK2640 H: wheelbase 1.67, 3.07 long, 1.385 wide, 2.36 high
truck     a tipping lorry with three axles, its body a file of its own
combine   a combine harvester, with a header for grain and one for maize
shovel    a wheel loader, with a bucket, forks and a log grab
digger    an excavator on tracks, with a bucket, a hammer and a grab"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop import *
from tractor import arch, hoop, lamps_behind


# ---- Little E: about half as large as its big brother, and rounder

def little():
    spots = [(.34, .235, .50, .90), (.55, .25, .48, .93), (.80, .255, .46, .92), (1.0, .245, .46, .88), (1.12, .22, .48, .82), (1.17, .18, .52, .76)]
    skin([hoop(y, w, lo, hi, .15, belly=.03) for y, w, lo, hi in spots], 'paint', .012, angle=60, caps=True)
    both(arch(.50, 12, 165, .24, .60, 'paint', .03, .05, 22, 0, .42))
    both(arch(.295, 20, 160, .26, .50, 'paint', .02, .03, 16, .95, .24))
    both(box((.24, -.02, .60), (.05, .62, .34), 'paint', .05, 3))
    # the smile: a chrome mouth with a dark inside
    smile = [(math.sin(a) * .15, 1.185 - abs(math.sin(a)) * .035, .60 - math.cos(a) * .075 + .02) for a in [(-1.25 + 2.5 * k / 12) for k in range(13)]]
    pipe(smile, .020, 'chrome', 10, 1)
    pipe([(x * .86, y + .004, z + .022) for x, y, z in smile[1:-1]], .012, 'red', 8, 1)
    both(rod((.165, 1.15, .635), (.185, 1.165, .66), .020, 'chrome', 10, .004))
    both(rod((.19, 1.13, .60), (.205, 1.145, .60), .032, 'pink', 16, .008))
    # iron below
    box((0, .35, .42), (.30, 1.25, .22), 'cast', .05, 3)
    box((0, .95, .28), (.52, .09, .09), 'cast', .03)
    both(rod((.24, .95, .24), (.38, .95, .24), .06, 'cast', 14, .01))
    both(rod((.20, 0, .42), (.34, 0, .42), .10, 'cast', 16, .015))
    box((0, .02, .66), (.44, .40, .05), 'black', .02)
    # seat, column and wheel, all a little too large
    box((0, -.04, .76), (.36, .32, .12), 'seat', .05, 4)
    turned(box((0, -.22, .92), (.34, .09, .32), 'seat', .04, 4), 'X', .15, (0, -.22, .78))
    rod((0, .40, .84), (0, .26, 1.04), .024, 'black', 12)
    pipe([(math.sin(TAU * k / 20) * .15, .26 - math.cos(TAU * k / 20) * .06, 1.05 + math.cos(TAU * k / 20) * .12) for k in range(21)], .015, 'black', 8, 1)
    # a crooked little chimney with a lid
    pipe([(.12, .72, .90), (.12, .72, 1.08), (.13, .70, 1.16), (.12, .71, 1.26)], .032, 'chrome', 14)
    turned(rod((.12, .71, 1.275), (.12, .71, 1.29), .042, 'chrome', 16, .004), 'Y', .5, (.09, .71, 1.28))
    for z in (.98, 1.12):
        rod((.12, .72, z), (.12, .72, z + .018), .040, 'steel', 16, .004)
    # name on both sides, hook behind, lamps
    both(box((.283, .76, .72), (.012, .50, .11), 'black', .005))
    letters('LITTLE E', (.291, .76, .72), .066, 'white', 'right', .004)
    letters('LITTLE E', (-.291, .76, .72), .066, 'white', 'left', .004)
    box((0, -.34, .24), (.08, .24, .05), 'cast', .01)
    rod((0, -.40, .18), (0, -.40, .30), .014, 'steel', 10)
    both(box((.42, -.49, .60), (.10, .03, .05), 'red', .008))
    # number plate
    box((0, -.29, .58), (.26, .015, .08), 'yellow', .004)
    letters('E-1', (0, -.30, .58), .045, 'black', 'behind', .002)


def bow():
    for s in (1, -1):
        skin([[(s * .02, y, z * .35), (s * .13, y * 1.4, z), (s * .20, y * .8, z * .9)] for y, z in [(.05 * math.cos(TAU * k / 12), .08 * math.sin(TAU * k / 12)) for k in range(13)]], 'pink', .012)
    rod((0, -.05, 0), (0, .05, 0), .04, 'red', 14, .012)


def cap():
    rows = [[(math.cos(TAU * k / 28) * r, math.sin(TAU * k / 28) * r, z) for k in range(28)] for z, r in ((0, .17), (.05, .168), (.10, .145), (.135, .09), (.147, .002))]
    skin(rows, 'blue', closed=True, angle=50)
    skin([[(x, .10 + .15 * math.sqrt(max(0, 1 - (x / .16) ** 2)) * v + .03, .012 - .035 * v) for x in [-.155 + .031 * k for k in range(11)]] for v in (0, .5, 1)], 'blue', .012)
    rod((0, 0, .14), (0, 0, .165), .018, 'white', 12, .005)
    letters('E', (0, .160, .065), .07, 'white', 'ahead', .008)


def party():
    rows = [[(math.cos(TAU * k / 24) * r, math.sin(TAU * k / 24) * r, z) for k in range(24)] for z, r in ((0, .13), (.10, .095), (.20, .06), (.36, .004))]
    skin(rows, 'yellow', closed=True, angle=50)
    for k in range(14):
        a, z = k * 2.4, .03 + k * .021
        r = .13 * (1 - z / .37)
        rod((math.cos(a) * r, math.sin(a) * r, z), (math.cos(a) * (r + .006), math.sin(a) * (r + .006), z + .002), .017, ('red', 'blue', 'white')[k % 3], 12)
    for k in range(16):
        t = k * 2.39996
        rod((0, 0, .36), (math.cos(t) * .045, math.sin(t) * .045, .36 + .045 * math.sin(k * 1.7)), .008, 'pink', 6)


# ---- the compact tractor

def ck():
    B = 1.67
    spots = [(.62, .245, .80, 1.24), (.95, .25, .76, 1.225), (1.4, .245, .72, 1.18), (1.75, .235, .70, 1.12), (1.98, .215, .70, 1.05), (2.09, .19, .72, .98)]
    skin([hoop(y, w, lo, hi, .12, belly=.012) for y, w, lo, hi in spots], 'paint', .012, angle=60)
    skin([[(-w, y, z - .003), (-w * .6, y, z + .014), (0, y, z + .018), (w * .6, y, z + .014), (w, y, z - .003)] for y, w, z in [(.66, .13, 1.254), (1.4, .11, 1.196), (1.85, .06, 1.10)]], 'paint', angle=60)
    both(arch(.60, 25, 150, .30, .70, 'paint', .024, .05, 22, 0, .52, square=-.05))
    wall = [(math.cos(math.radians(a)) * .59, .52 + math.sin(math.radians(a)) * .59) for a in range(25, 151, 7)]
    both(plate(wall + [(y * .55, .52 + (z - .52) * .55) for y, z in reversed(wall)], .295, .315, 'paint', .005))
    box((0, .52, 1.12), (.46, .22, .34), 'black', .05, 3)               # dash
    box((0, .50, 1.30), (.34, .16, .05), 'black', .02)
    box((0, .43, 1.29), (.22, .02, .10), 'lens', .006)
    # nose: black grille with slats and slanted lamps
    box((0, 2.06, .84), (.38, .06, .26), 'black', .03, 3)
    for k in range(7):
        box((0, 2.095, .755 + k * .028), (.32, .02, .008), 'cast', .003, 1)
    both(turned(box((.135, 2.075, .985), (.15, .05, .06), 'lens', .02, 3), 'Y', .28, (.135, 2.07, .985)))
    box((0, 2.10, .955), (.10, .02, .045), 'black', .008)
    letters('ARON', (0, 2.112, .955), .026, 'chrome', 'ahead', .003)
    both(box((.256, 1.42, 1.02), (.012, .56, .10), 'black', .005))
    letters('CK2640', (.264, 1.42, 1.02), .066, 'white', 'right', .003)
    letters('CK2640', (-.264, 1.42, 1.02), .066, 'white', 'left', .003)
    both(box((.254, 1.62, .86), (.012, .44, .10), 'black', .005))
    for k in range(5):
        both(box((.262, 1.62, .825 + k * .018), (.012, .40, .006), 'cast', .002, 1))
    # iron: gearbox, engine, front axle, bumper
    box((0, .12, .54), (.38, 1.0, .40), 'cast', .05, 3)
    box((0, 1.25, .60), (.30, 1.4, .30), 'cast', .04, 3)
    box((0, 1.3, .44), (.22, .7, .10), 'black', .03)
    box((0, 2.12, .56), (.50, .10, .16), 'cast', .02)
    both(rod((.17, 2.05, .56), (.17, 2.05, .74), .03, 'cast', 10))
    box((0, B, .38), (.72, .12, .12), 'cast', .03)
    both(rod((.30, B, .36), (.42, B, .34), .08, 'cast', 14, .01))
    both(rod((.26, 0, .52), (.40, 0, .52), .12, 'cast', 18, .015))
    rod((-.28, B - .11, .40), (.28, B - .11, .40), .018, 'chrome', 10)
    both(rod((.21, 1.2, .52), (.21, 1.2, .68), .038, 'yellow', 14, .008))
    pipe([(-.12, 1.1, .5), (-.2, 1.0, .40), (-.24, 1.3, .32), (-.26, 1.55, .30)], .022, 'worn', 10)
    # platform, pedals, steps
    both(box((.40, .42, .565), (.34, .58, .03), 'black', .01))
    for k in range(6):
        both(box((.40, .20 + k * .085, .585), (.30, .02, .012), 'rubber', .003, 1))
    both(pipe([(.54, .30, .55), (.56, .30, .34), (.56, .54, .34), (.54, .54, .55)], .013, 'black', 8))
    for x in (.24, .36):
        box((x, .66, .68), (.08, .10, .02), 'rubber', .006)
        rod((x, .70, .60), (x, .66, .68), .010, 'worn', 8)
    # seat, wheel, levers
    box((0, -.02, .88), (.36, .34, .12), 'black', .04, 3)
    box((0, .02, 1.00), (.46, .44, .12), 'seat', .05, 4)
    turned(box((0, -.20, 1.22), (.44, .11, .40), 'seat', .05, 4), 'X', .14, (0, -.20, 1.04))
    both(box((.25, 0, 1.20), (.05, .30, .04), 'seat', .015))
    rod((0, .52, 1.26), (0, .40, 1.36), .022, 'black', 12)
    pipe([(math.sin(TAU * k / 24) * .185, .39 - math.cos(TAU * k / 24) * .10, 1.37 + math.cos(TAU * k / 24) * .15) for k in range(25)], .013, 'black', 8, 1)
    for t in range(3):
        a = TAU * t / 3
        rod((0, .39, 1.365), (math.sin(a) * .18, .39 - math.cos(a) * .10, 1.37 + math.cos(a) * .15), .009, 'cast', 8)
    for x, y, c in ((.29, .16, 'orange'), (.29, .06, 'yellow'), (-.29, .14, 'black')):
        rod((x, y, .98), (x, y + .03, 1.16), .008, 'steel', 8)
        rod((x, y + .03, 1.15), (x, y + .032, 1.20), .018, c, 10, .005)
    pipe([(.24, .58, 1.0), (.33, .56, 1.1), (.33, .52, 1.26)], .010, 'steel', 8)
    rod((.33, .52, 1.25), (.33, .515, 1.31), .022, 'black', 10, .006)       # the joystick for the loader
    # roll bar with its lamps
    both(pipe([(.42, -.30, .62), (.43, -.31, 1.4), (.41, -.33, 2.18), (.34, -.335, 2.32), (.0, -.335, 2.34)], .032, 'black', 10))
    both(box((.42, -.30, .74), (.10, .13, .20), 'black', .01))
    both(rod((.40, -.32, 1.50), (.47, -.32, 1.50), .020, 'steel', 10))
    both(box((.54, -.40, 1.00), (.10, .04, .06), 'red', .008))
    both(box((.54, .28, 1.12), (.07, .04, .05), 'amber', .008))
    turned(box((0, -.40, 1.52), (.24, .02, .24), 'orange', .004), 'Y', 0)
    # three-point linkage
    for s in (1, -1):
        rod((s * .15, -.36, .40), (s * .30, -.98, .38), .018, 'worn', 10)
        rod((s * .315, -.98, .38), (s * .27, -.98, .38), .034, 'steel', 14, .005)
        rod((s * .17, -.36, .80), (s * .25, -.62, .76), .020, 'cast', 10)
        rod((s * .25, -.62, .76), (s * .24, -.72, .39), .012, 'worn', 8)
    rod((0, -.38, .72), (0, -.80, .64), .018, 'worn', 10)
    rod((0, -.38, .52), (0, -.48, .52), .022, 'steel', 10)
    box((0, -.44, .30), (.07, .30, .04), 'cast', .008)


def ck_roof():
    box((0, .02, 2.36), (1.02, 1.12, .07), 'paint', .035, 4, (.94, .94))
    both(rod((.38, -.33, 2.24), (.38, -.10, 2.33), .016, 'black', 8))


def ck_loader():
    for s in (1, -1):
        plate([(.94, 1.24), (.94, 1.12), (1.5, 1.12), (2.1, 1.06), (2.52, .46), (2.62, .46), (2.62, .55), (2.2, 1.16), (2.1, 1.22)], s * .365, s * .425, 'paint', .01)
    rod((-.36, 2.2, 1.12), (.36, 2.2, 1.12), .035, 'paint', 14)


def ck_loader_posts():
    for s in (1, -1):
        box((s * .36, 1.02, .82), (.07, .14, .76), 'black', .015)
        box((s * .28, 1.02, .52), (.22, .20, .09), 'black', .015)


def ck_bucket():
    """It turns about (2.57, .50)."""
    for s in (1, -1):
        plate([(2.50, .32), (2.62, .32), (2.62, .76), (2.52, .76)], s * .33, s * .46, 'black', .008)
    curve = [(3.12, .08), (2.84, .07), (2.73, .09), (2.66, .16), (2.63, .28), (2.65, .42), (2.70, .53), (2.78, .60)]
    skin([[(-.72, y, z), (.72, y, z)] for y, z in curve], 'black', .02)
    for s in (1, -1):
        plate(curve + [(2.86, .58)], s * .705, s * .725, 'black', .005)
    box((0, 3.11, .078), (1.46, .10, .026), 'steel', .006)


def ck_tiller():
    """A rotary tiller: a hood over a shaft of bent blades."""
    rod((-.62, -1.35, .26), (.62, -1.35, .26), .045, 'cast', 14)
    for k in range(9):
        x = -.56 + k * .14
        for j in range(4):
            a = j * TAU / 4 + k * .6
            tip = (x + (.07 if j % 2 else -.07), -1.35 + math.cos(a) * .235, .26 + math.sin(a) * .235)
            pipe([(x, -1.35 + math.cos(a) * .04, .26 + math.sin(a) * .04), (x, -1.35 + math.cos(a) * .2, .26 + math.sin(a) * .2), tip], .014, 'worn', 6)
    skin([[(-.72, y, z), (.72, y, z)] for y, z in ((-1.02, .30), (-1.04, .46), (-1.16, .56), (-1.40, .58), (-1.58, .50), (-1.66, .36), (-1.74, .10))], 'paint', .018)
    for s in (1, -1):
        plate([(-1.02, .12), (-1.02, .46), (-1.16, .57), (-1.40, .58), (-1.58, .50), (-1.64, .12)], s * .70, s * .73, 'paint', .005)
        rod((s * .30, -.98, .38), (s * .22, -1.10, .74), .024, 'black', 8)
    box((0, -1.24, .66), (.24, .26, .20), 'cast', .04, 3)
    rod((0, -.48, .52), (0, -1.10, .64), .030, 'yellow', 14)
    rod((-.22, -1.10, .74), (.22, -1.10, .74), .022, 'black', 8)
    rod((0, -.80, .64), (0, -1.08, .74), .018, 'worn', 8)


def ck_mower():
    """A rotary mower: a flat round-cornered deck on a small wheel."""
    outline = [(-.62, -1.05), (.62, -1.05), (.76, -1.25), (.76, -1.85), (.45, -2.28), (-.45, -2.28), (-.76, -1.85), (-.76, -1.25)]
    lo, hi = [(x, y, .16) for x, y in outline], [(x, y, .34) for x, y in outline]
    skin([lo, hi], 'paint', .018, closed=True)
    put('deck', [(x, y, .345) for x, y in outline] + [(x * .97, y, .37) for x, y in outline], [tuple(range(8)), tuple(reversed(range(8, 16)))] + [(k, (k + 1) % 8, 8 + (k + 1) % 8, 8 + k) for k in range(8)], 'paint', .008)
    box((0, -1.60, .46), (.24, .30, .18), 'cast', .04, 3)
    rod((0, -.48, .52), (0, -1.46, .48), .030, 'yellow', 14)
    for s in (1, -1):
        rod((s * .30, -.98, .38), (s * .30, -1.2, .38), .024, 'black', 8)
        rod((s * .28, -1.12, .38), (0, -1.14, .72), .022, 'black', 8)
        rod((0, -1.14, .72), (s * .3, -2.2, .38), .018, 'black', 8)
    rod((0, -.80, .64), (0, -1.12, .72), .018, 'worn', 8)
    rod((-.4, -1.6, .20), (.4, -1.6, .20), .03, 'steel', 6)
    pipe([(0, -2.2, .40), (0, -2.45, .42), (0, -2.55, .30)], .026, 'cast', 8)
    thing = lathe([(-.06, .05), (-.06, .13), (-.03, .155), (.03, .155), (.06, .13), (.06, .05)], 'rubber', 28)
    moved(thing, (0, -2.56, .16))
    rod((-.07, -2.56, .16), (.07, -2.56, .16), .05, 'steel', 12)


# ---- the lorry

def truck():
    F, R = 4.55, (-.68, .68)
    # cab: its side view drawn once and cut as wide as it is
    side = [(3.80, 1.02), (3.80, 3.02), (3.92, 3.13), (5.35, 3.13), (5.52, 3.02), (5.80, 2.02), (5.86, 1.60), (5.86, 1.02), (5.16, 1.02), (5.05, 1.28), (4.82, 1.45), (4.55, 1.51), (4.28, 1.45), (4.05, 1.28), (3.94, 1.02)]
    plate(side, -1.20, 1.20, 'paint', .07, 4)
    # windows, a black band round them
    both(plate([(4.45, 1.98), (4.45, 2.78), (5.30, 2.78), (5.50, 1.98)], 1.195, 1.212, 'window', .02))
    both(plate([(3.98, 2.10), (3.98, 2.78), (4.34, 2.78), (4.34, 2.10)], 1.195, 1.208, 'window', .02))
    both(plate([(4.40, 1.10), (4.405, 1.94), (4.415, 1.94), (4.41, 1.5)], 1.19, 1.206, 'black', .001, 1))
    both(plate([(5.56, 1.60), (5.54, 1.95), (5.55, 1.95), (5.57, 1.60)], 1.19, 1.206, 'black', .001, 1))
    skin([[(-1.06, 5.832, 2.00), (0, 5.850, 2.00), (1.06, 5.832, 2.00)], [(-1.04, 5.575, 2.90), (0, 5.593, 2.90), (1.04, 5.575, 2.90)]], 'window', .02)
    pipe([(-.10, 5.86, 2.02), (-.30, 5.80, 2.30), (-.44, 5.75, 2.52)], .010, 'black', 6)
    pipe([(.50, 5.86, 2.02), (.30, 5.80, 2.30), (.16, 5.75, 2.52)], .010, 'black', 6)
    # grille and badge
    box((0, 5.86, 1.60), (1.70, .05, .46), 'black', .03, 3)
    for k in range(5):
        box((0, 5.892, 1.44 + k * .075), (1.60, .02, .026), 'chrome', .006)
    box((0, 5.885, 1.90), (.80, .03, .12), 'black', .01)
    letters('ARON', (0, 5.903, 1.90), .085, 'chrome', 'ahead', .008)
    # bumper with lamps, plate
    box((0, 5.90, .84), (2.46, .30, .46), 'white', .08, 4)
    box((0, 6.04, .74), (1.3, .05, .16), 'black', .02)
    for s in (1, -1):
        lamp((s * .92, 6.035, .90), (.36, .17))
        lamp((s * 1.14, 6.02, .90), (.07, .17), 'amber')
        lamp((s * .92, 6.035, .70), (.18, .08))
        pipe([(s * 1.19, 5.44, 2.85), (s * 1.40, 5.60, 2.80), (s * 1.40, 5.60, 2.05), (s * 1.19, 5.52, 2.0)], .016, 'black', 8)
        box((s * 1.41, 5.56, 2.52), (.22, .09, .44), 'black', .035, 3)
        box((s * 1.41, 5.512, 2.52), (.18, .008, .39), 'chrome', .004, 1)
        box((s * 1.40, 5.56, 2.16), (.20, .09, .20), 'black', .03, 3)
        # steps and door handle
        for k, z in enumerate((.50, .80)):
            box((s * 1.14, 5.42, z), (.20, .42, .035), 'worn', .008)
            box((s * 1.10, 5.42, z + .14), (.12, .46, .26), 'black', .02)
        box((s * 1.214, 4.56, 1.80), (.02, .16, .04), 'black', .006)
        pipe([(s * 1.20, 4.38, 1.55), (s * 1.26, 4.37, 1.6), (s * 1.26, 4.37, 2.2), (s * 1.20, 4.38, 2.25)], .013, 'chrome', 8)
        # mudguards
        g = arch(.62, 8, 172, .84, 1.22, 'black', .02, .04, 18, F, .53)
        if s < 0:
            g.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); g.data.flip_normals()
    for x in (-.8, -.4, 0, .4, .8):
        box((x, 5.40, 3.155), (.14, .06, .05), 'amber', .012)
    beacon(-.9, 4.3, 3.13); beacon(.9, 4.3, 3.13)
    # chassis
    both(box((.40, 1.5, .84), (.09, 7.0, .22), 'cast', .012))
    for y in (-1.7, -.68, .0, .68, 1.9, 3.0, 4.0):
        box((0, y, .84), (.76, .10, .16), 'cast', .012)
    box((0, 4.6, 1.0), (.74, 1.4, .5), 'cast', .05)
    for y in (F, *R):
        rod((-.85, y, .53), (.85, y, .53), .075, 'cast', 14)
        rod((-.17, y, .53), (.17, y, .53), .20 if y != F else .09, 'cast', 18, .04)
        both(box((.44, y, .66), (.08, 1.0 if y == F else .62, .09), 'worn', .02))
    rod((0, -.6, .60), (0, 3.6, .72), .055, 'worn', 14)
    # tank, battery box, air bottles, side guards
    rod((-.86, 2.0, .74), (-.86, 3.2, .74), .33, 'steel', 32, .03)
    for y in (2.25, 2.95):
        rod((-.86, y - .03, .74), (-.86, y + .03, .74), .338, 'black', 32, .004)
    rod((-1.08, 3.0, 1.0), (-1.10, 3.0, 1.05), .06, 'yellow', 14, .008)
    box((.86, 2.7, .74), (.60, .90, .54), 'black', .04, 3)
    both(rod((.70, 1.62, .66), (.70, 1.98, .66), .12, 'black', 18, .03))
    box((0, 3.62, 1.35), (1.7, .16, .8), 'black', .03)
    pipe([(1.04, 3.62, .9), (1.04, 3.62, 1.6), (1.04, 3.62, 2.9), (1.04, 3.56, 3.10)], .065, 'chrome', 16)
    for k in range(4):
        rod((1.04, 3.62, 1.3 + k * .3), (1.04, 3.62, 1.33 + k * .3), .076, 'steel', 16)
    # behind: lamps, bar, flaps
    box((0, -2.02, .70), (2.3, .10, .14), 'cast', .015)
    lamps_behind(-2.08, .72, .95)
    both(box((.92, -1.36, .50), (.62, .02, .46), 'rubber', .005))
    # the ram that lifts the body
    rod((0, 3.05, .84), (0, 3.02, 1.40), .10, 'black', 18, .01)


def truck_bed():
    """The body. It turns about the hinge (y -1.75, z 1.22)."""
    y0, y1, lo, hi = 3.40, -2.02, 1.32, 2.46
    box((0, (y0 + y1) / 2, 1.27), (2.40, y0 - y1, .10), 'paint', .015)
    both(box((.42, .7, 1.16), (.10, 5.3, .14), 'cast', .015))
    for y in (-1.6, -.6, .4, 1.4, 2.4):
        box((0, y, 1.18), (2.3, .08, .10), 'cast', .01)
    for s in (1, -1):
        skin([[(s * 1.20, y0, lo), (s * 1.20, y1, lo)], [(s * 1.24, y0, hi), (s * 1.24, y1 - .05, hi)]], 'paint', .04)
        rod((s * 1.24, y0 + .02, hi), (s * 1.24, y1 - .05, hi), .055, 'paint', 8)
        for k in range(7):
            y = y0 - .20 - k * .82
            box((s * 1.265, y, 1.88), (.07, .12, 1.12), 'paint', .015)
        box((s * 1.31, .84, 1.90), (.02, 1.30, .52), 'black', .01)
        letters('ARON', (s * 1.322, .84, 1.90), .30, 'white', 'right' if s > 0 else 'left', .01)
    skin([[(-1.2, y0, lo), (1.2, y0, lo)], [(-1.24, y0 + .02, hi), (1.24, y0 + .02, hi)]], 'paint', .04)
    # the roof over the cab
    box((0, 3.62, 2.50), (2.46, .56, .06), 'paint', .015)
    both(box((1.0, 3.62, 2.44), (.06, .5, .10), 'paint', .01))
    for x in (-.8, .8):
        rod((x, y1 - .02, hi + .04), (x + .16, y1 - .02, hi + .04), .05, 'steel', 14)
    both(rod((.52, -1.75, 1.22), (.40, -1.75, 1.22), .07, 'steel', 14))


def truck_gate():
    """The side behind, hung at its top (-2.04, 2.50)."""
    y1, lo, hi = -2.02, 1.32, 2.46
    skin([[(-1.2, y1, lo), (1.2, y1, lo)], [(-1.24, y1 - .05, hi), (1.24, y1 - .05, hi)]], 'paint', .04)
    for x in (-.75, 0, .75):
        box((x, y1 - .05, 1.86), (.10, .06, 1.1), 'paint', .015)


def load_sand():
    heap(-1.19, 1.19, 3.36, -1.98, 2.10, .46, 'sand', .02, 20)


def load_rock():
    import random
    r = random.Random(5)
    heap(-1.19, 1.19, 3.36, -1.98, 1.95, .30, 'rock', .04, 10)
    for k in range(64):
        x, y = r.uniform(-.98, .98), r.uniform(-1.7, 3.1)
        s = r.uniform(.14, .36)
        z = 1.98 + .32 * (1 - (x / 1.2) ** 2) + r.uniform(-.03, .10)
        pts = [Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() * s * r.uniform(.75, 1.1) for _ in range(14)]
        bm = bmesh.new()
        for p in pts:
            bm.verts.new((x + p.x, y + p.y, z + p.z * .75))
        out = bmesh.ops.convex_hull(bm, input=bm.verts)
        faces = [[v.index for v in f.verts] for f in bm.faces if not bm.verts.index_update()]
        verts = [v.co.copy() for v in bm.verts]
        bm.free()
        put('rock', verts, faces, 'rock', .015, 1, angle=20)


# ---- the combine harvester

def combine():
    F, R = 1.9, -2.0
    # the body: side view with a chin, panels either side
    side = [(-3.45, 1.30), (-3.55, 1.80), (-3.40, 2.55), (-2.9, 2.80), (1.35, 2.80), (1.45, 2.70), (1.45, 1.30), (1.05, 1.02), (-1.2, .98), (-2.9, 1.12)]
    plate(side, -1.14, 1.14, 'paint', .06, 4)
    for s in (1, -1):
        for a, b in ((-2.85, -1.55), (-1.45, -.1), (0.0, 1.25)):
            box((s * 1.165, (a + b) / 2, 1.98), (.06, b - a, 1.18), 'paint', .035, 3)
            box((s * 1.20, (a + b) / 2, 2.44), (.012, b - a - .3, .05), 'black', .005)
        box((s * 1.205, -.78, 1.98), (.018, 1.0, .30), 'black', .006)
        letters('ARON', (s * 1.216, -.78, 1.98), .20, 'white', 'right' if s > 0 else 'left', .01)
        for k in range(8):                   # the sieve for the radiator
            box((s * 1.20, -2.2, 1.55 + k * .10), (.016, .9, .03), 'black', .004, 1)
        g = arch(.70, 40, 150, .84, 1.18, 'paint', .025, .04, 14, R, .56)
        if s < 0:
            g.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); g.data.flip_normals()
    # the grain tank on top with its lids open
    for s in (1, -1):
        skin([[(s * 1.0, -1.5, 2.78), (s * 1.0, 1.1, 2.78)], [(s * 1.18, -1.66, 3.10), (s * 1.18, 1.2, 3.10)]], 'black', .025)
    skin([[(-1.0, -1.5, 2.78), (1.0, -1.5, 2.78)], [(-1.18, -1.66, 3.10), (1.18, -1.66, 3.10)]], 'black', .025)
    skin([[(-1.0, 1.1, 2.78), (1.0, 1.1, 2.78)], [(-1.18, 1.2, 3.10), (1.18, 1.2, 3.10)]], 'black', .025)
    heap(-1.08, 1.08, -1.58, 1.15, 2.90, .22, 'grain', .012, 18)
    # iron: axles, final drives, frame
    rod((-1.0, F, .92), (1.0, F, .92), .16, 'cast', 18, .02)
    both(box((.78, F, 1.02), (.20, .50, .60), 'cast', .06, 3))
    box((0, R, .60), (1.7, .22, .20), 'cast', .04)
    box((0, R, .86), (.5, .3, .4), 'cast', .04)
    both(rod((.80, R, .56), (.95, R, .56), .13, 'cast', 16, .015))
    box((0, .4, .95), (1.6, 2.6, .14), 'cast', .03)
    # the straw chopper behind
    skin([[(-.98, y, z), (.98, y, z)] for y, z in ((-3.2, 1.45), (-3.62, 1.30), (-3.78, .96), (-3.70, .80))], 'black', .03)
    for k in range(9):
        box((-.88 + k * .22, -3.66, .92), (.02, .30, .24), 'worn', .004, 1)
    lamps_behind(-3.60, 1.66, .85)
    # ladder and railing on the left
    for y in (1.55, 1.95):
        rod((-1.42, y, .62), (-1.30, y, 1.76), .02, 'black', 8)
    for k in range(5):
        box((-1.41 + k * .025, 1.75, .66 + k * .25), (.16, .40, .03), 'worn', .006)
    box((-1.16, 1.85, 1.74), (.50, 1.1, .05), 'worn', .01)
    pipe([(-1.38, 2.38, 1.76), (-1.38, 2.38, 2.6), (-1.38, 2.0, 2.62), (-1.38, 1.98, 1.76)], .016, 'yellow', 8)
    # exhaust, beacon
    rod((.7, -2.6, 2.75), (.7, -2.6, 3.12), .07, 'black', 18, .01)
    pipe([(.7, -2.6, 3.1), (.7, -2.6, 3.2), (.7, -2.72, 3.26)], .05, 'chrome', 14)
    # cab
    cabin((.80, 1.50, 2.72), (.84, 1.46, 2.92), 1.66, 3.02, mid=2.0, over=.12)
    beacon(-.72, 1.55, 3.14)
    for x in (-.6, -.3, .3, .6):
        lamp((x, 3.08, 3.06), (.14, .07))
    both(pipe([(.92, 2.85, 2.9), (1.2, 3.05, 2.9), (1.34, 3.05, 2.8)], .014, 'black', 8))
    both(box((1.36, 3.03, 2.58), (.22, .06, .42), 'black', .03, 3))
    both(box((1.36, 2.995, 2.58), (.18, .006, .37), 'chrome', .004, 1))
    # feeder house down to the header
    plate([(1.3, 1.62), (1.3, 1.02), (3.36, .34), (3.36, .92)], -.62, .62, 'paint', .03, 3)
    both(rod((.70, 1.5, .90), (.70, 2.4, .72), .055, 'black', 16, .006))
    both(rod((.70, 2.4, .72), (.70, 3.1, .56), .032, 'chrome', 14))


def combine_pipe():
    """The pipe that empties the tank. It turns about the upright through (-1.02, 1.0); at rest it lies back along the machine."""
    rod((-1.02, 1.0, 2.62), (-1.02, 1.0, 3.12), .16, 'paint', 24, .02)
    pipe([(-1.02, 1.0, 3.0), (-1.02, 1.0, 3.18), (-1.04, .8, 3.22), (-1.10, -.4, 3.22), (-1.16, -3.6, 3.20)], .14, 'paint', 20)
    rod((-1.16, -3.55, 3.20), (-1.16, -3.72, 3.10), .15, 'rubber', 20, .01, .13)
    rod((-1.13, -1.9, 3.21), (-1.13, -1.94, 3.21), .15, 'steel', 20)


W = 2.42


def header_grain():
    """The table with its reel, five metres wide."""
    trough = [(3.42, 1.06), (3.36, .92), (3.36, .40), (3.44, .20), (3.62, .13), (3.86, .15), (4.10, .13), (4.36, .10)]
    skin([[(-W, y, z), (W, y, z)] for y, z in trough], 'paint', .03)
    for s in (1, -1):
        plate([(3.34, .92), (3.34, .16), (4.42, .08), (4.78, .10), (4.70, .22), (4.30, .62), (3.70, .92)], s * W, s * (W + .035), 'paint', .01)
        rod((s * (W + .02), 4.70, .14), (s * (W + .02), 5.15, .10), .05, 'paint', 12, 0, .008)
    # auger with its two spirals to the middle
    rod((-W + .03, 3.72, .42), (W - .03, 3.72, .42), .12, 'steel', 22)
    for s in (1, -1):
        rows = []
        for k in range(110):
            a, x = s * k * TAU / 14, s * (.55 + (W - .60) * k / 109)
            rows.append([(x, 3.72 + math.cos(a) * r, .42 + math.sin(a) * r) for r in (.11, .24)])
        skin(rows, 'steel', .008, angle=60)
    for k in range(10):
        a = k * 2.4
        rod((-.42 + k * .094, 3.72, .42), (-.42 + k * .094, 3.72 + math.cos(a) * .26, .42 + math.sin(a) * .26), .010, 'worn', 6)
    # the knife: fingers
    box((0, 4.38, .10), (2 * W, .07, .02), 'steel', .004)
    for k in range(49):
        x = -W + .04 + k * (2 * W - .08) / 48
        rod((x, 4.36, .10), (x, 4.54, .10), .014, 'worn', 6, 0, .003)
    # reel
    c = (4.42, .86)
    rod((-W + .06, *c), (W - .06, *c), .055, 'yellow', 14)
    for x in (-W + .10, -W / 2, 0, W / 2, W - .10):
        for k in range(6):
            a = TAU * k / 6 + .2
            rod((x, *c), (x, c[0] + math.cos(a) * .50, c[1] + math.sin(a) * .50), .016, 'yellow', 6)
    for k in range(6):
        a = TAU * k / 6 + .2
        y, z = c[0] + math.cos(a) * .50, c[1] + math.sin(a) * .50
        rod((-W + .08, y, z), (W - .08, y, z), .022, 'yellow', 8)
        for j in range(24):
            x = -W + .16 + j * (2 * W - .32) / 23
            rod((x, y, z), (x, y - .05, z - .17), .007, 'worn', 5)
    for s in (1, -1):
        box((s * (W + .01), 3.98, .98), (.06, 1.0, .08), 'paint', .015)
        rod((s * (W - .02), 3.6, .72), (s * (W - .02), 4.0, .92), .03, 'black', 12)


def header_maize():
    """Six long snouts, between which the stalks go."""
    skin([[(-W, y, z), (W, y, z)] for y, z in ((3.42, 1.04), (3.36, .90), (3.36, .36), (3.46, .20), (3.80, .18))], 'paint', .03)
    rod((-W + .03, 3.66, .50), (W - .03, 3.66, .50), .12, 'steel', 20)
    for s in (1, -1):
        rows = []
        for k in range(80):
            a, x = s * k * TAU / 14, s * (.5 + (W - .55) * k / 79)
            rows.append([(x, 3.66 + math.cos(a) * r, .50 + math.sin(a) * r) for r in (.11, .24)])
        skin(rows, 'steel', .008, angle=60)
        plate([(3.34, .92), (3.34, .16), (4.0, .16), (4.0, .52), (3.70, .92)], s * W, s * (W + .035), 'paint', .01)
    for k in range(7):
        x = -W + .05 + k * (2 * W - .10) / 6
        rows = []
        for y, w, h in ((3.86, .24, .70), (4.2, .24, .66), (4.6, .20, .54), (5.0, .13, .34), (5.3, .06, .18), (5.42, .015, .09)):
            rows.append([(x + math.sin(a) * w, y, .07 + max(0, math.cos(a)) * h) for a in [(-1.57 + 3.14 * j / 8) for j in range(9)]])
        skin(rows, 'paint', .015, angle=50, caps=False)
        box((x, 5.43, .085), (.05, .08, .05), 'worn', .015)
        if k < 6:
            m = x + (2 * W - .10) / 12
            for s in (1, -1):
                rod((m + s * .06, 3.9, .32), (m + s * .06, 4.75, .22), .035, 'steel', 10)


# ---- the wheel loader

def shovel():
    F, R = 1.45, -1.45
    # bonnet behind, falling to the back
    side = [(-.50, 1.02), (-.50, 1.98), (-.62, 2.04), (-2.1, 1.92), (-2.55, 1.78), (-2.72, 1.55), (-2.72, 1.02)]
    plate(side, -.72, .72, 'paint', .07, 4)
    plate([(-2.45, .70), (-2.45, 1.08), (-2.95, 1.08), (-3.02, .98), (-3.0, .78), (-2.9, .70)], -1.05, 1.05, 'cast', .06, 4)       # the weight
    box((0, -2.735, 1.42), (1.10, .03, .56), 'black', .02)
    for k in range(8):
        box((0, -2.752, 1.20 + k * .064), (1.0, .02, .018), 'cast', .004, 1)
    for s in (1, -1):
        box((s * .73, -1.55, 1.50), (.016, 1.0, .24), 'black', .006)
        letters('ARON', (s * .742, -1.55, 1.50), .17, 'white', 'right' if s > 0 else 'left', .01)
        for y in (F, R):
            g = arch(.89, 42 if y == R else 60, 140 if y == R else 150, .66, 1.26, 'paint', .03, .05, 14, y, .78)
            if s < 0:
                g.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); g.data.flip_normals()
        lamp((s * .80, -2.96, 1.16), (.20, .09), 'red', -1)
    # front frame and joint
    plate([(.35, .62), (.35, 1.2), (.50, 2.0), (.80, 2.02), (1.2, 1.35), (2.05, 1.0), (2.05, .62)], -.33, .33, 'paint', .04, 3)
    rod((0, .10, .60), (0, .10, 1.24), .10, 'cast', 18, .02)
    box((0, .12, .92), (.36, .56, .30), 'cast', .04)
    box((0, -1.4, .86), (.80, 2.5, .44), 'cast', .05, 3)
    for y in (F, R):
        box((0, y, .78), (1.3, .30, .28), 'cast', .07, 4)
        both(rod((.60, y, .78), (.80, y, .78), .24, 'cast', 20, .03))
    # cab, ladder, exhaust
    box((0, -.05, 1.30), (1.36, 1.10, .22), 'black', .04, 3)
    cabin((.66, -.58, .52), (.70, -.60, .60), 1.44, 2.86, mid=-.1, over=.10)
    for x in (-.5, .5):
        lamp((x, .76, 2.92), (.18, .09))
        lamp((x, -.76, 2.92), (.18, .09), 'lens', -1)
    both(rod((.50, .86, 1.98), (.62, .86, 2.18), .018, 'black', 8))
    both(lamp((.62, .88, 2.22), (.20, .13)) or box((.62, .915, 2.22), (.18, .02, .11), 'lens', .008))
    beacon(-.42, -.30, 2.99)
    for y in (-.32, .02):
        rod((-1.08, y, .50), (-.84, y, 1.42), .018, 'black', 8)
    for k in range(4):
        box((-1.06 + k * .07, -.15, .55 + k * .25), (.16, .34, .03), 'worn', .006)
    pipe([(-.92, .10, 1.42), (-.96, .10, 1.9), (-.80, .10, 2.3)], .015, 'yellow', 8)
    rod((.42, -1.5, 1.95), (.42, -1.5, 2.42), .06, 'black', 18, .01)
    pipe([(.42, -1.5, 2.4), (.42, -1.5, 2.55), (.42, -1.62, 2.62)], .045, 'chrome', 14)
    rod((-.35, -1.3, 1.96), (-.35, -1.3, 2.20), .11, 'black', 20, .02)


def shovel_arms():
    """The lift arms with the lever that tilts. They turn about (.62, 1.87); the game draws the rams."""
    for s in (1, -1):
        plate([(.55, 1.98), (.55, 1.76), (1.2, 1.70), (2.1, 1.20), (2.62, .36), (2.80, .34), (2.86, .46), (2.42, 1.36), (1.4, 1.98)], s * .44, s * .56, 'paint', .015)
    plate([(1.7, 1.50), (1.9, 1.95), (2.05, 1.95), (2.12, 1.25), (2.0, 1.2)], -.07, .07, 'paint', .02)
    rod((-.54, 2.3, 1.10), (.54, 2.3, 1.10), .08, 'paint', 16)


def shovel_coupling():
    """It turns about (2.74, .42), with the tool."""
    for s in (1, -1):
        plate([(2.72, .26), (2.90, .26), (2.90, 1.0), (2.76, 1.0)], s * .36, s * .60, 'black', .012)
    rod((-.6, 2.82, .92), (.6, 2.82, .92), .05, 'black', 14)


def shovel_bucket():
    c = [(4.02, .10), (3.40, .09), (3.12, .14), (2.96, .30), (2.92, .56), (2.98, .86), (3.10, 1.06), (3.22, 1.14)]
    skin([[(-1.36, y, z), (1.36, y, z)] for y, z in c], 'paint', .04)
    for s in (1, -1):
        plate(c + [(3.36, 1.08)], s * 1.33, s * 1.38, 'paint', .012)
    box((0, 4.02, .105), (2.76, .20, .045), 'steel', .01)
    for k in range(9):
        box((-1.28 + k * .32, 4.20, .11), (.11, .26, .06), 'worn', .014, 1, (.8, 1))
    for x in (-.8, -.4, 0, .4, .8):
        box((x, 2.93, .56), (.05, .06, .56), 'cast', .01)
    shovel_coupling()


def shovel_forks():
    shovel_coupling()
    for z in (.36, .98):
        box((0, 2.98, z), (1.70, .08, .10), 'black', .015)
    for x in (-.8, -.4, 0, .4, .8):
        box((x, 2.98, .9), (.05, .05, 1.1), 'black', .01)
    box((0, 2.98, 1.44), (1.66, .05, .05), 'black', .01)
    for x in (-.42, .42):
        box((x, 3.06, .56), (.14, .06, .92), 'steel', .012)
        plate([(3.04, .08), (3.04, .17), (3.5, .15), (4.42, .11), (4.42, .09)], x - .07, x + .07, 'steel', .008)
    # a pallet with sacks
    for x in (-.55, 0, .55):
        box((x, 3.80, .22), (.10, 1.1, .10), 'plank', .008, 1)
    for k in range(7):
        box((0, 3.32 + k * .16, .29), (1.25, .12, .03), 'plank', .006, 1)


def fork_sacks():
    for z in range(3):
        for k in range(4):
            box((-.30 + .60 * (k % 2), 3.55 + .50 * (k // 2), .42 + z * .20), (.58, .48, .20), 'skinny' if (z + k) % 3 else 'white', .08, 4)


def shovel_grab():
    shovel_coupling()
    box((0, 2.98, .70), (1.30, .10, .70), 'black', .03)
    for x in (-.55, -.18, .18, .55):
        pipe([(x, 2.98, .30), (x, 3.3, .14), (x, 3.8, .10), (x, 4.12, .18)], .042, 'paint', 8)
    for x in (-.36, .36):
        pipe([(x, 2.96, 1.02), (x, 3.15, 1.38), (x, 3.7, 1.42), (x, 4.05, 1.08), (x, 4.06, .78)], .055, 'paint', 8)
        rod((x, 3.0, .74), (x, 3.42, 1.30), .04, 'black', 12)


def grab_logs():
    for x, y, z, r in ((0, 3.40, .38, .22), (.05, 3.78, .40, .20), (-.05, 3.56, .74, .21), (.1, 3.90, .72, .15)):
        rod((-1.7 + x, y, z), (1.7 + x, y, z), r, 'plank', 18, .012, r * .9)
        rod((-1.712 + x, y, z), (-1.70 + x, y, z), r * .86, 'skinny', 18)
        rod((1.70 + x, y, z), (1.712 + x, y, z), r * .76, 'skinny', 18)


# ---- the excavator

def digger_base():
    """What stays where it is while the house turns."""
    box((0, 0, .62), (1.5, 1.5, .34), 'cast', .06, 3)
    rod((0, 0, .72), (0, 0, .98), .62, 'cast', 40, .02)
    both(box((1.02, 0, .46), (.24, 2.9, .30), 'cast', .05, 3))


def digger():
    # the house: panels, a rounded weight behind
    side = [(-1.75, 1.02), (-1.75, 1.95), (-1.62, 2.02), (.55, 1.92), (.68, 1.80), (.68, 1.02)]
    plate(side, .28, 1.24, 'paint', .05, 4)
    plate([(-1.75, 1.02), (-1.75, 1.98), (-1.62, 2.02), (-.52, 2.0), (-.52, 1.02)], -1.24, .30, 'paint', .05, 4)
    rows = []
    for z, g in ((1.0, -.04), (1.05, 0), (1.70, 0), (1.80, -.05), (1.84, -.16)):
        rows.append([(math.cos(a) * (1.26 + g), -1.70 - math.sin(a) * (.62 + g), z) for a in [math.pi * k / 24 for k in range(25)]])
    skin(rows, 'cast', angle=50, caps=True)
    letters('ARON', (0, -2.325, 1.42), .26, 'white', 'behind', .02)
    for s in (1, -1):
        for k in range(7):
            box((s * 1.248, -1.15, 1.35 + k * .075), (.02, .8, .022), 'black', .004, 1)
        box((s * 1.248, -.42 if s < 0 else .02, 1.50), (.016, .02, .7), 'black', .002, 1)
    box((1.25, .14, 1.62), (.016, .86, .22), 'black', .006)
    letters('ARON', (1.262, .14, 1.62), .16, 'white', 'right', .01)
    box((.3, .14, .99), (1.9, 1.3, .08), 'cast', .02)
    box((-.74, .30, 1.04), (1.0, 1.80, .12), 'black', .03)
    # cab, left of the boom
    cabin((.46, -.42, 1.12), (.45, -.40, .98), 1.14, 2.76, mid=.12, x=-.76, over=.05)
    box((-.76, 1.14, 1.32), (.90, .03, .34), 'paint', .01)
    for x in (-1.0, -.52):
        lamp((x, 1.09, 2.84), (.15, .08))
    beacon(-.98, -.22, 2.88)
    pipe([(-1.22, .95, 2.5), (-1.42, 1.08, 2.5), (-1.44, 1.08, 2.4)], .013, 'black', 8)
    box((-1.45, 1.06, 2.20), (.18, .05, .36), 'black', .025, 3)
    box((-1.45, 1.03, 2.20), (.15, .006, .31), 'chrome', .004, 1)
    pipe([(1.16, .62, 1.9), (1.16, .62, 2.3), (1.16, -.4, 2.34), (1.16, -.42, 1.98)], .016, 'yellow', 8)
    rod((.95, -1.1, 2.0), (.95, -1.1, 2.26), .055, 'black', 16, .008)
    pipe([(.95, -1.1, 2.24), (.95, -1.1, 2.36), (.95, -1.2, 2.42)], .04, 'chrome', 12)
    # foot of the boom
    for x in (-.17, .23):
        plate([(.30, 1.0), (.30, 1.66), (.56, 1.92), (.92, 1.60), (1.0, 1.0)], x - .025 + .02, x + .025 + .02, 'cast', .01)


def boom():
    """It turns about (.56, 1.60); the stick hangs at its end. The game draws the rams."""
    x = .05
    plate([(.42, 1.56), (.60, 1.86), (1.9, 2.78), (2.5, 3.02), (3.1, 2.98), (3.86, 2.60), (3.92, 2.46), (3.78, 2.40), (3.0, 2.62), (2.5, 2.60), (2.0, 2.34), (.72, 1.46), (.52, 1.42)], x - .17, x + .17, 'paint', .025, 3)
    rod((x - .24, 3.84, 2.52), (x + .24, 3.84, 2.52), .07, 'steel', 18, .01)
    rod((x - .24, .56, 1.60), (x + .24, .56, 1.60), .08, 'steel', 18, .01)
    rod((x, 1.95, 2.76), (x, 1.98, 2.98), .09, 'paint', 8)
    for s in (1, -1):
        pipe([(x + s * .19, .8, 1.75), (x + s * .19, 1.9, 2.55), (x + s * .19, 2.6, 2.86), (x + s * .19, 3.4, 2.78)], .016, 'black', 8)
        rod((x + s * .06, 2.45, 2.52), (x + s * .06, 2.45, 2.60), .02, 'black', 8)
        rod((x + s * .22, 2.12, 2.42), (x + s * .15, 2.12, 2.42), .07, 'steel', 12)
    lamp((x + .24, 2.36, 2.60), (.12, .12))


def stick():
    """It turns about (3.84, 2.52). The tool hangs at (.05, 4.05, .98)."""
    x = .05
    plate([(3.36, 3.02), (3.50, 3.12), (3.94, 2.74), (4.02, 2.30), (4.14, 1.10), (4.10, .92), (3.98, .90), (3.88, 1.0), (3.70, 2.36), (3.62, 2.62)], x - .125, x + .125, 'paint', .02, 3)
    rod((x - .16, 4.05, .98), (x + .16, 4.05, .98), .06, 'steel', 14, .008)
    rod((x - .15, 3.98, 2.62), (x + .15, 3.98, 2.62), .05, 'steel', 12)


def digger_bucket():
    """It hangs from the pin (0, 0, 0) of the stick, open towards the machine."""
    c = [(-.62, -.72), (-.40, -.86), (-.12, -.88), (.16, -.76), (.34, -.50), (.36, -.22), (.26, .02)]
    skin([[(-.48, y, z), (.48, y, z)] for y, z in c], 'cast', .035)
    for s in (1, -1):
        plate(c + [(-.10, .02), (-.44, -.42)], s * .46, s * .50, 'cast', .01)
        plate([(-.10, -.10), (-.08, .10), (.10, .10), (.40, .06), (.34, -.10)], s * .15, s * .19, 'cast', .01)
    rod((-.22, 0, 0), (.22, 0, 0), .05, 'steel', 14)
    rod((-.22, .33, .04), (.22, .33, .04), .045, 'steel', 14)
    for k in range(5):
        turned(box((-.40 + k * .20, -.70, -.68), (.09, .24, .06), 'steel', .012, 1, (.8, 1)), 'X', -.52, (0, -.64, -.72))


def digger_hammer():
    for s in (1, -1):
        plate([(-.20, .12), (.42, .12), (.36, -.30), (.24, -.34), (-.14, -.34), (-.22, -.20)], s * .15, s * .20, 'black', .012)
    box((0, .05, -.62), (.34, .36, .72), 'yellow', .05, 3)
    box((0, .05, -.62), (.36, .20, .50), 'black', .02)
    for z in (-.36, -.90):
        for x in (-.12, .12):
            for y in (-.09, .19):
                rod((x, y, z - .03), (x, y, z + .03), .03, 'steel', 6, .004)
    rod((0, .05, -.98), (0, .05, -1.10), .10, 'cast', 18, .015)
    rod((0, .05, -1.08), (0, .05, -.98 - .0), .07, 'steel', 18)
    rod((0, .05, -.95), (0, .05, -.965), .02, 'steel', 6)
    rod((-.22, 0, 0), (.22, 0, 0), .05, 'steel', 14)
    rod((-.22, .33, .04), (.22, .33, .04), .045, 'steel', 14)


def digger_grab():
    rod((-.22, 0, 0), (.22, 0, 0), .05, 'steel', 14)
    rod((0, 0, .02), (0, 0, -.26), .09, 'cast', 18, .02)
    rod((0, 0, -.26), (0, 0, -.40), .20, 'black', 24, .03)
    for k in range(5):
        a = TAU * k / 5 + .3
        c, s = math.cos(a), math.sin(a)
        pipe([(c * .14, s * .14, -.36), (c * .42, s * .42, -.44), (c * .50, s * .50, -.70), (c * .28, s * .28, -.90), (c * .05, s * .05, -.93)], .042, 'yellow', 8)
        rod((c * .12, s * .12, -.30), (c * .36, s * .36, -.36), .03, 'black', 10)
        pipe([(c * .30, s * .30, -.88), (c * .16, s * .16, -.92), (c * .04, s * .04, -.94)], .05, 'worn', 6)


def track(steel):
    """One track, its middle at the origin: 3.6 m long, 0.58 wide, with its wheels."""
    r, half = .40, 1.36
    def way(t):                              # along the belt, 0 to 1: place and direction
        straight, bend = 2 * half, math.pi * r
        s = (t % 1) * (2 * straight + 2 * bend)
        if s < straight: return (-half + s, .06), 0.0
        s -= straight
        if s < bend: a = s / r; return (half + math.sin(a) * r, .06 + r - math.cos(a) * r), a
        s -= bend
        if s < straight: return (half - s, .06 + 2 * r), math.pi
        s -= straight
        a = s / r
        return (-half - math.sin(a) * r, .06 + r + math.cos(a) * r), math.pi + a
    belt = [way(k / 72)[0] for k in range(72)]
    skin([[(-.27, y, z) for y, z in belt], [(.27, y, z) for y, z in belt]], 'rubber', .035, closed=True)
    n = 44
    for k in range(n):
        (y, z), a = way(k / n)
        b = box((0, y, z - .03), (.58, .125, .035) if steel else (.56, .07, .05), 'worn' if steel else 'rubber', .008, 1)
        if steel:
            b2 = box((0, y + .03, z - .058), (.56, .02, .035), 'worn', .004, 1)
            turned(b2, 'X', a, (0, y, z))
        turned(b, 'X', a, (0, y, z))
    for y in (-half, half):
        lathe_ = lathe([(-.20, .06), (-.20, .33), (-.12, .35), (.12, .35), (.20, .33), (.20, .06)], 'cast', 32)
        moved(lathe_, (0, y, .46))
        rod((.18, y, .46), (.27, y, .46), .16, 'cast', 20, .02)
        for k in range(8):
            t = TAU * k / 8
            rod((.20, y + math.cos(t) * .24, .46 + math.sin(t) * .24), (.225, y + math.cos(t) * .24, .46 + math.sin(t) * .24), .022, 'steel', 6)
    for k in range(6):
        y = -.95 + k * .38
        rod((-.20, y, .215), (.22, y, .215), .125, 'cast', 20, .015)
    for y in (-.45, .45):
        rod((-.15, y, .80), (.17, y, .80), .07, 'cast', 16, .01)


# ---- the fire engine: the lorry's cab and frame, and a body full of hoses

def fire():
    truck()
    y0, y1, lo, hi = 3.42, -2.04, 1.14, 2.50
    box((0, (y0 + y1) / 2, 1.20), (2.44, y0 - y1, .12), 'black', .015)
    # the crew's cabin and the body behind it
    box((0, 2.86, 1.86), (2.40, 1.12, 1.30), 'paint', .06, 3)
    both(plate([(2.42, 1.90), (2.42, 2.38), (3.30, 2.38), (3.30, 1.90)], 1.195, 1.212, 'window', .02))
    both(box((1.212, 2.40, 1.66), (.02, .16, .04), 'black', .006))
    box((0, .13, 1.86), (2.40, 4.34, 1.32), 'paint', .04, 3)
    for s in (1, -1):
        # shutters of ribbed aluminium, each in its frame
        for y, w in ((1.52, 1.34), (.06, 1.34), (-1.36, 1.24)):
            box((s * 1.205, y, 1.90), (.03, w, 1.06), 'steel', .008)
            for k in range(8):
                box((s * 1.226, y, 1.44 + k * .118), (.02, w - .08, .085), 'worn' if k == 0 else 'steel', .012, 1)
            box((s * 1.24, y, 1.44), (.03, w * .6, .04), 'black', .008)
        # white band, yellow squares and the word
        box((s * 1.215, 2.86, 1.62), (.02, 1.08, .16), 'white', .004, 1)
        for k in range(17):
            if k % 2:
                box((s * 1.222, 2.22 - k * .262, 1.30), (.03, .25, .12), 'yellow', .004, 1)
            else:
                box((s * 1.222, 2.22 - k * .262, 1.30), (.03, .25, .12), 'white', .004, 1)
        letters('112', (s * 1.206, 4.06, 1.76), .17, 'white', 'right' if s > 0 else 'left', .008)
        pipe([(s * 1.10, 2.0, 2.52), (s * 1.10, 2.0, 2.62), (s * 1.10, -1.9, 2.62), (s * 1.10, -1.9, 2.52)], .022, 'steel', 8)
        # reels of hose at the back of the cabin
        moved(lathe([(-.05, .10), (-.05, .27), (.05, .27), (.05, .10)], 'red', 24), (s * 1.17, 2.62, .80))
        for k in range(3):
            moved(lathe([(-.045, .15 + k * .035), (0, .19 + k * .035), (.045, .15 + k * .035)], 'hose', 24), (s * 1.18, 2.62, .80))
    # the ladder on the roof
    for x in (.24, .78):
        for z in (2.66, 2.80):
            rod((x, 2.6, z), (x, -2.5, z), .024, 'steel', 8)
    for k in range(17):
        rod((.24, 2.5 - k * .30, 2.66), (.78, 2.5 - k * .30, 2.66), .016, 'steel', 6)
        rod((.24, 2.5 - k * .30, 2.66), (.24, 2.35 - k * .30, 2.80), .010, 'steel', 5)
        rod((.78, 2.5 - k * .30, 2.66), (.78, 2.35 - k * .30, 2.80), .010, 'steel', 5)
    for y in (2.2, .2, -1.7):
        box((.51, y, 2.57), (.7, .08, .14), 'cast', .01)
    # the water cannon
    rod((-.45, 2.7, 2.50), (-.45, 2.7, 2.62), .20, 'black', 20, .02)
    rod((-.45, 2.7, 2.62), (-.45, 2.7, 3.14), .085, 'red', 14, .01)
    box((-.45, 2.72, 3.20), (.24, .30, .20), 'red', .05, 3)
    rod((-.45, 2.80, 3.22), (-.45, 3.72, 3.38), .070, 'chrome', 16, .006, .052)
    rod((-.45, 3.68, 3.374), (-.45, 3.90, 3.415), .050, 'black', 16, .01, .085)
    for s in (1, -1):
        pipe([(-.45 + s * .08, 2.60, 3.22), (-.45 + s * .17, 2.42, 3.25), (-.45 + s * .17, 2.36, 3.18)], .016, 'black', 6)
    # blue lamps
    box((0, 4.95, 3.17), (1.9, .30, .06), 'black', .02)
    for x in (-.72, .72):
        box((x, 4.95, 3.27), (.44, .26, .16), 'siren', .05, 3)
    box((0, 4.95, 3.25), (.80, .22, .12), 'white', .03, 3)
    for s in (1, -1):
        rod((s * 1.0, -1.85, 2.52), (s * 1.0, -1.85, 2.70), .075, 'siren', 16, .02, .062)
        box((s * .55, 5.90, 1.36), (.18, .05, .08), 'siren', .012)
    # behind: a shutter, a hose rolled up
    box((0, -2.06, 1.86), (1.5, .03, 1.02), 'steel', .008)
    for k in range(8):
        box((0, -2.078, 1.42 + k * .118), (1.44, .02, .085), 'steel', .012, 1)
    for s in (1, -1):
        for k in range(5):
            b = box((s * .96, -2.068, 1.42 + k * .22), (.42, .02, .10), 'yellow' if k % 2 else 'red', .004, 1)
            turned(b, 'Y', s * .5, (s * .96, -2.06, 1.42 + k * .22))


# ---- the monster truck: a small pickup on wheels that are far too large

def monster():
    A, R = 1.55, .86                        # axles, wheels
    side = [(-2.52, 1.42), (-2.50, 2.02), (-.62, 2.06), (.95, 2.10), (2.30, 1.98), (2.60, 1.80), (2.62, 1.42), (2.38, 1.40), (2.22, 1.66), (1.90, 1.84), (1.55, 1.90), (1.20, 1.84), (.88, 1.66), (.72, 1.36),
            (-.72, 1.36), (-.88, 1.66), (-1.20, 1.84), (-1.55, 1.90), (-1.90, 1.84), (-2.22, 1.66), (-2.38, 1.40)]
    plate(side, -.96, .96, 'paint', .05, 3)
    # the cab: narrower at the top
    skin([[(-.90, -.70, 2.02), (.90, -.70, 2.02), (.90, 1.02, 2.06), (-.90, 1.02, 2.06)], [(-.76, -.56, 2.66), (.76, -.56, 2.66), (.76, .40, 2.68), (-.76, .40, 2.68)]], 'paint', closed=True, caps=True)
    skin([[(-.80, 1.00, 2.11), (0, 1.03, 2.11), (.80, 1.00, 2.11)], [(-.69, .45, 2.61), (0, .475, 2.61), (.69, .45, 2.61)]], 'window', .02)
    skin([[(-.78, -.70, 2.12), (.78, -.70, 2.12)], [(-.68, -.585, 2.58), (.68, -.585, 2.58)]], 'window', .02)
    for s in (1, -1):
        skin([[(s * .892, -.58, 2.12), (s * .892, .80, 2.12)], [(s * .785, -.48, 2.60), (s * .785, .36, 2.60)]], 'window', .02)
        box((s * .845, .10, 2.36), (.05, .07, .50), 'paint', .01, 2, (1, 1), (-s * .10, 0))
        box((s * 1.06, .78, 2.22), (.18, .08, .15), 'black', .03, 3)
        # flames along its side
        for col, k in (('yellow', 1.0), ('orange', .62)):
            f = [(2.50, 1.50), (2.50, 1.88), (2.05, 1.97), (1.75, 2.02), (1.30, 1.98), (.95, 2.03), (.70, 1.90), (.10, 2.00), (.50, 1.78), (-.35, 1.86), (.25, 1.64), (-.55, 1.62), (.35, 1.48), (.76, 1.44), (.90, 1.72), (1.20, 1.90), (1.55, 1.96), (1.95, 1.90), (2.26, 1.72), (2.40, 1.46)]
            f = [(2.50 + (y - 2.50) * (.55 + .45 * k), 1.74 + (z - 1.74) * k) for y, z in f] if k < 1 else f
            if k == 1.0:
                plate(f, s * .958, s * .972, col, 0)
        for y0, z0, l in ((.62, 1.90, .62), (.40, 1.74, .80), (.55, 1.56, .72)):
            plate([(y0 + .25, z0 - .05), (y0 + .22, z0 + .05), (y0 - .10, z0 + .045), (y0 - l + .15, z0 + .02), (y0 - .05, z0 - .02)], s * .972, s * .982, 'orange', 0)
        letters('ARON', (s * .966, -1.55, 1.955), .10, 'white', 'right' if s > 0 else 'left', .008)
        arch_ = arch(.98, 14, 166, .92, 1.16, 'black', .03, .04, 20, A, .90)
        back_ = arch(.98, 14, 166, .92, 1.16, 'black', .03, .04, 20, -A, .90)
        if s < 0:
            for g in (arch_, back_):
                g.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); g.data.flip_normals()
        # stacks behind the cab
        pipe([(s * .72, -.86, 1.9), (s * .72, -.86, 2.4), (s * .72, -.88, 2.86), (s * .74, -1.02, 3.02)], .065, 'chrome', 14)
        rod((s * .72, -.86, 2.10), (s * .72, -.86, 2.55), .088, 'chrome', 16, .01)
        lamp((s * .66, 2.625, 1.66), (.34, .16))
        lamp((s * .89, 2.60, 1.66), (.06, .16), 'amber')
        box((s * .74, -2.53, 1.86), (.28, .04, .12), 'red', .01)
    # the bed, black inside, with a bar and four lamps
    box((0, -1.62, 2.045), (1.56, 1.50, .03), 'black', .01)
    for s in (1, -1):
        rod((s * .80, -.98, 2.02), (s * .72, -.98, 2.86), .042, 'chrome', 12)
        rod((s * .72, -.98, 2.82), (s * .78, -2.25, 2.06), .034, 'chrome', 10)
    rod((-.74, -.98, 2.86), (.74, -.98, 2.86), .042, 'chrome', 12)
    for x in (-.54, -.18, .18, .54):
        rod((x, -1.02, 2.99), (x, -.88, 2.99), .13, 'black', 20, .02)
        rod((x, -.90, 2.99), (x, -.868, 2.99), .112, 'lens', 20, .008)
    # a motor that does not fit under its hood
    box((0, 1.52, 2.13), (.62, .66, .16), 'cast', .03, 3)
    box((0, 1.52, 2.30), (.40, .52, .20), 'chrome', .04, 3)
    for k in range(4):
        for s in (1, -1):
            pipe([(s * .30, 1.30 + k * .15, 2.12), (s * .46, 1.29 + k * .15, 2.22), (s * .54, 1.24 + k * .15, 2.34)], .030, 'chrome', 8)
    box((0, 1.56, 2.46), (.54, .30, .14), 'red', .03, 3, (1, .8))
    for s in (1, -1):
        rod((s * .13, 1.70, 2.47), (s * .13, 1.735, 2.47), .062, 'black', 16, .004)
    # its nose
    box((0, 2.635, 1.68), (.92, .05, .22), 'black', .02)
    for k in range(6):
        box((-.375 + k * .15, 2.665, 1.68), (.03, .02, .18), 'chrome', .006)
    pipe([(-.80, 2.62, 1.40), (-.72, 2.80, 1.42), (.72, 2.80, 1.42), (.80, 2.62, 1.40)], .05, 'chrome', 12)
    pipe([(-.45, 2.78, 1.42), (-.38, 2.84, 1.62), (.38, 2.84, 1.62), (.45, 2.78, 1.42)], .035, 'chrome', 10)
    box((0, 2.70, 1.33), (1.3, .20, .10), 'black', .03)
    # frame, axles, springs
    both(box((.42, 0, 1.20), (.10, 4.6, .16), 'yellow', .015))
    for y in (-2.0, -1.0, 0, 1.0, 2.0):
        box((0, y, 1.20), (.80, .08, .12), 'yellow', .01)
    box((0, .5, 1.02), (.50, 1.0, .40), 'cast', .06, 3)
    for y in (A, -A):
        rod((-.95, y, R), (.95, y, R), .085, 'cast', 16)
        ball = lathe([(-.24, .05), (-.20, .16), (-.08, .22), (.08, .22), (.20, .16), (.24, .05)], 'chrome', 24)
        moved(ball, (0, y, R))
        rod((0, y, R), (0, y * .25, 1.0), .045, 'chrome', 12)
        for s in (1, -1):
            for d in (.20, -.20):
                a, b = Vector((s * .60, y + d, R + .04)), Vector((s * .52, y + d * 2.0, 1.62))
                rod(a, b, .030, 'steel', 8)
                coil = [a.lerp(b, .15 + .75 * k / 48) + Vector((math.cos(k * TAU / 8), math.sin(k * TAU / 8), 0)) * .070 for k in range(49)]
                pipe(coil, .017, 'red', 5, 0)
            rod((s * .60, y, R - .06), (s * .42, y - math.copysign(1.05, y), 1.14), .035, 'yellow', 10)


ALL = dict(
    fire=lambda: trio('fire', fire, 512), monster=lambda: trio('monster', monster, 512),
    little=lambda: trio('little', little), bow=lambda: trio('bow', bow, 256, False), cap=lambda: trio('cap', cap, 256, False), party=lambda: trio('party', party, 256, False),
    ck=lambda: trio('ck', ck), ck_roof=lambda: trio('ck_roof', ck_roof, 256, False, 256), ck_loader=lambda: trio('ck_loader', ck_loader, 256, False, 256), ck_loader_posts=lambda: trio('ck_loader_posts', ck_loader_posts, 128, False), ck_bucket=lambda: trio('ck_bucket', ck_bucket, 256, False),
    ck_tiller=lambda: trio('ck_tiller', ck_tiller, 512, False, 256), ck_mower=lambda: trio('ck_mower', ck_mower, 512, False, 256),
    truck=lambda: trio('truck', truck), truck_bed=lambda: trio('truck_bed', truck_bed, 512, False), truck_gate=lambda: trio('truck_gate', truck_gate, 256, False, 256), sand=lambda: trio('sand', load_sand, 512, False), rock=lambda: trio('rock', load_rock, 512, False),
    combine=lambda: trio('combine', combine), combine_pipe=lambda: trio('combine_pipe', combine_pipe, 256, False, 256),
    header_grain=lambda: trio('header_grain', header_grain, 1024, False), header_maize=lambda: trio('header_maize', header_maize, 512, False),
    shovel=lambda: trio('shovel', shovel, 512), fork_sacks=lambda: trio('fork_sacks', fork_sacks, 128, False), grab_logs=lambda: trio('grab_logs', grab_logs, 256, False), shovel_arms=lambda: trio('shovel_arms', shovel_arms, 256, False, 256), shovel_bucket=lambda: trio('shovel_bucket', shovel_bucket, 512, False), shovel_forks=lambda: trio('shovel_forks', shovel_forks, 512, False), shovel_grab=lambda: trio('shovel_grab', shovel_grab, 512, False),
    digger=lambda: trio('digger', digger, 512), digger_base=lambda: trio('digger_base', digger_base, 256, False), boom=lambda: trio('boom', boom, 256, True, 256), stick=lambda: trio('stick', stick, 256, False, 256), digger_bucket=lambda: trio('digger_bucket', digger_bucket, 512, False),
    digger_hammer=lambda: trio('digger_hammer', digger_hammer, 512, False), digger_grab=lambda: trio('digger_grab', digger_grab, 512, False),
    track_steel=lambda: trio('track_steel', lambda: track(True), 512, False), track_rubber=lambda: trio('track_rubber', lambda: track(False), 512, False))

def crew(everything, file):
    """Each model in a Blender of its own, four at a time."""
    if sys.argv[1:2] == ['--one']:
        everything[sys.argv[2]]()
        sys.exit()
    import concurrent.futures, subprocess
    def alone(name):
        out = subprocess.run([sys.executable, file, '--one', name], capture_output=True, text=True)
        said = [l for l in out.stdout.splitlines() if 'triangles' in l]
        return '\n'.join(said) if out.returncode == 0 else f'{name} FAILED\n' + '\n'.join(out.stderr.splitlines()[-6:])
    with concurrent.futures.ThreadPoolExecutor(4) as hands:
        for said in hands.map(alone, sys.argv[1:] or everything):
            print(said, flush=True)


if __name__ == '__main__':
    crew(ALL, __file__)
