"""The motocross bike, its wheel and who rides it: python art/moto.py [name ...]. Origin on the ground between the wheels, y ahead."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet import *
from wonders import ring

A, R = .74, .34                                 # axles, wheels


def ball(at, r, stuff, long=1.0, n=18):
    t = lathe([(-r * math.cos(math.pi * k / 10) * long, max(r * math.sin(math.pi * k / 10), .0005)) for k in range(11)], stuff, n, 80)
    return moved(turned(t, 'Y', -math.pi / 2), at)


def limb(a, b, ra, rb, stuff):
    rod(a, b, ra, stuff, 16, 0, rb)
    ball(a, ra, stuff); ball(b, rb, stuff)


def moto():
    # the fork, with a guard before each leg
    for s in (1, -1):
        rod((s * .095, A, R), (s * .095, .60, .72), .024, 'chrome', 14)
        rod((s * .095, .635, .63), (s * .095, .50, 1.00), .033, 'yellow', 14, .004)
        box((s * .102, .755, .47), (.045, .035, .26), 'white', .012, 3, (1, 1), (0, -.075))
    rod((-.125, A, R), (.125, A, R), .018, 'steel', 12)
    box((0, .50, 1.00), (.27, .09, .035), 'cast', .012)
    box((0, .565, .82), (.26, .08, .035), 'cast', .012)
    # the bar, its pad, grips and hand guards
    pipe([(-.40, .32, 1.13), (-.25, .37, 1.14), (-.12, .45, 1.07), (.12, .45, 1.07), (.25, .37, 1.14), (.40, .32, 1.13)], .013, 'steel', 10)
    rod((-.11, .43, 1.11), (.11, .43, 1.11), .032, 'black', 14, .008)
    for s in (1, -1):
        rod((s * .28, .36, 1.14), (s * .41, .317, 1.13), .020, 'rubber', 12, .004)
        skin([[(s * .20, .44, 1.17), (s * .33, .43, 1.18), (s * .42, .36, 1.17)], [(s * .20, .45, 1.10), (s * .33, .44, 1.09), (s * .42, .37, 1.09)]], 'white', .012)
    # its plate with a number
    plate([(-.125, .82), (-.105, .74), (.105, .74), (.125, .82), (.115, 1.03), (.07, 1.06), (-.07, 1.06), (-.115, 1.03)], -.008, .008, 'white', .004)
    o = bpy.context.scene.objects[-1]
    turned(o, 'Z', math.pi / 2); turned(o, 'X', .33); moved(o, (0, .74, .13)); o.data.transform(Matrix.Translation((0, 0, 0)))
    # mudguards: a long beak before, a tail behind
    skin([[(-.055 - .02 * math.sin(k / 8 * math.pi), y, z), (0, y, z + .022), (.055 + .02 * math.sin(k / 8 * math.pi), y, z)] for k, (y, z) in enumerate([(.44, .76), (.55, .795), (.68, .80), (.80, .785), (.92, .75), (1.02, .70), (1.09, .645), (1.13, .60)])], 'paint', .012)
    skin([[(-.10 + .035 * k / 5, y, z), (0, y, z + .03), (.10 - .035 * k / 5, y, z)] for k, (y, z) in enumerate([(-.42, .88), (-.58, .895), (-.75, .92), (-.92, .955), (-1.05, .985), (-1.12, .99)])], 'paint', .014)
    box((0, -1.115, .965), (.09, .03, .035), 'red', .008)
    # tank and shrouds, and the long seat
    skin([[(-w, y, z0), (-w * 1.1, y, (z0 + z1) / 2), (-w * .6, y, z1), (0, y, z1 + .012), (w * .6, y, z1), (w * 1.1, y, (z0 + z1) / 2), (w, y, z0)] for y, w, z0, z1 in [(.40, .075, .80, .955), (.30, .115, .76, .985), (.14, .125, .74, .985), (.0, .10, .74, .955), (-.10, .085, .74, .93)]], 'paint', closed=False, caps=True)
    rod((0, .22, .99), (0, .22, 1.02), .035, 'black', 16, .006)
    skin([[(-w, y, z - .07), (-w, y, z - .01), (-w * .6, y, z + .012), (w * .6, y, z + .012), (w, y, z - .01), (w, y, z - .07)] for y, w, z in [(.16, .06, .985), (.02, .075, .965), (-.20, .09, .945), (-.45, .095, .945), (-.66, .075, .965), (-.74, .05, .975)]], 'seat', caps=True)
    for s in (1, -1):
        plate([(.52, .90), (.50, .66), (.40, .56), (.26, .60), (.06, .74), (.02, .86), (.20, .93), (.38, .965)], s * .150, s * .163, 'paint', .005)
        plate([(.43, .84), (.40, .72), (.20, .76), (.10, .82), (.24, .87)], s * .164, s * .168, 'white', 0)
        plate([(-.22, .86), (-.24, .62), (-.36, .60), (-.62, .74), (-.80, .905), (-.60, .915), (-.40, .90)], s * .118, s * .130, 'paint', .005)
        plate([(-.28, .84), (-.29, .69), (-.38, .67), (-.55, .78), (-.60, .87)], s * .131, s * .135, 'white', 0)
        letters('7', (s * .137, -.41, .78), .13, 'black', 'right' if s > 0 else 'left', .004)
        letters('ARON', (s * .170, .25, .815), .062, 'black', 'right' if s > 0 else 'left', .004)
        box((s * .115, .37, .73), (.05, .06, .26), 'cast', .01)      # radiator
        # frame and swing arm
        pipe([(s * .03, .50, .92), (s * .09, .30, .80), (s * .11, -.10, .66), (s * .10, -.24, .42)], .022, 'cast', 10)
        pipe([(s * .02, .48, .82), (s * .05, .36, .44), (s * .08, .24, .27), (s * .08, -.18, .27), (s * .10, -.24, .42)], .018, 'cast', 10)
        pipe([(s * .07, -.10, .80), (s * .07, -.44, .85), (s * .06, -.66, .90)], .014, 'cast', 8)
        rod((s * .085, -.22, .42), (s * .095, -A - .04, R), .030, 'steel', 8, .008, .022)
        box((s * .20, -.18, .37), (.12, .06, .018), 'worn', .004)
    rod((-.12, -A, R), (.12, -A, R), .017, 'steel', 12)
    # the motor
    box((0, .02, .40), (.20, .42, .22), 'cast', .05, 4)
    for s in (1, -1):
        rod((s * .10, -.04, .40), (s * .135, -.04, .40), .115, 'worn', 24, .012)
        rod((s * .10, .13, .38), (s * .125, .13, .38), .075, 'cast', 20, .01)
    for k in range(6):
        box((0, .13 + k * .006, .53 + k * .030), (.19 - .008 * (k == 5), .19, .014), 'steel', .004, 1)
    box((0, .16, .71), (.14, .15, .06), 'cast', .015)
    box((0, .22, .245), (.18, .30, .02), 'steel', .006)
    # exhaust along the right side
    pipe([(.03, .24, .66), (.07, .36, .58), (.13, .36, .44), (.17, .18, .40), (.17, -.04, .56), (.165, -.28, .70), (.165, -.42, .76)], .024, 'chrome', 14)
    rod((.165, -.42, .76), (.155, -.86, .90), .050, 'steel', 20, .012)
    rod((.155, -.85, .897), (.154, -.90, .913), .026, 'black', 14, .004)
    # spring, chain, sprocket
    rod((0, -.24, .46), (0, -.14, .80), .018, 'chrome', 12)
    pipe([(math.cos(k * TAU / 8) * .042, -.235 + .085 * k / 56 + math.sin(k * TAU / 8) * .040, .50 + .26 * k / 56) for k in range(57)], .010, 'red', 6, 0)
    pipe([(-.105, -.05, .455), (-.105, -A, R + .095), (-.105, -A - .09, R), (-.105, -A, R - .095), (-.105, -.05, .355)], .010, 'black', 6, 2)
    rod((-.112, -A, R), (-.098, -A, R), .095, 'yellow', 26)


def moto_wheel():
    """Radius 1 and 1 wide, its axle along x, as the tyres of the others. Drawn .34 large and .12 wide."""
    k = .12 / R
    skin_ = [(-.50, .74), (-.52, .84), (-.44, .93), (-.22, .955), (0, .96), (.22, .955), (.44, .93), (.52, .84), (.50, .74)]
    lathe(skin_, 'rubber', 48, 50)
    for n in range(26):
        a = n * TAU / 26
        for x, wide, off in ((0, .24, 0), (-.34, .20, .5), (.34, .20, .5)):
            b = box((x, 0, .965), (wide, .105, .085), 'rubber', .012, 1)
            turned(b, 'X', a + off * TAU / 26)
    lathe([(-.40, .76), (-.36, .70), (-.12, .665), (.12, .665), (.36, .70), (.40, .76)], 'paint', 48, 50)
    lathe([(-.62, .03), (-.62, .10), (-.42, .15), (-.38, .075), (.38, .075), (.42, .15), (.62, .10), (.62, .03)], 'steel', 20, 40)
    for n in range(18):
        a = n * TAU / 18
        s = 1 if n % 2 else -1
        rod((s * .38, math.sin(a) * .13, math.cos(a) * .13), (0, math.sin(a + .5 * s) * .68, math.cos(a + .5 * s) * .68), .010, 'chrome', 5)
    lathe([(-.47, .15), (-.47, .36), (-.44, .36), (-.44, .15)], 'worn', 26, 40)


def moto_rider():
    """Stands on the pegs, a little bent over the bar."""
    for s in (1, -1):
        foot, knee, hip = (s * .20, -.19, .47), (s * .215, .06, .82), (s * .10, -.24, 1.12)
        limb((s * .205, -.20, .46), (s * .21, -.10, .66), .060, .068, 'black')
        box((s * .205, -.13, .405), (.095, .29, .07), 'black', .025, 3)
        box((s * .23, -.10, .60), (.07, .10, .20), 'white', .02, 3)
        limb((s * .21, -.10, .68), knee, .066, .076, 'paint')
        box((s * .222, .105, .80), (.10, .06, .17), 'black', .025, 3)
        limb(knee, hip, .080, .098, 'paint')
        sh, el, ha = (s * .19, .06, 1.50), (s * .43, .12, 1.33), (s * .345, .335, 1.16)
        limb(sh, el, .068, .054, 'paint')
        limb(el, ha, .054, .040, 'white')
        box((ha[0], ha[1], ha[2]), (.095, .09, .075), 'black', .028, 3)
    ball((0, -.22, 1.13), .15, 'paint')
    skin([[(math.sin(a) * w, y + math.cos(a) * d * .9, z - math.cos(a) * d * .35) for a in [TAU * k / 16 for k in range(16)]] for y, z, w, d in [(-.27, 1.05, .11, .10), (-.23, 1.14, .155, .125), (-.12, 1.28, .165, .125), (.0, 1.42, .205, .13), (.05, 1.51, .17, .10), (.08, 1.565, .07, .065)]], 'paint', caps=True)
    # a shield on chest and back
    skin([[(-.12, .10, 1.47), (0, .125, 1.48), (.12, .10, 1.47)], [(-.12, .02, 1.33), (0, .05, 1.33), (.12, .02, 1.33)], [(-.09, -.05, 1.22), (0, -.02, 1.22), (.09, -.05, 1.22)]], 'white', .02)
    letters('7', (0, -.20, 1.36), .20, 'white', 'behind', .012)
    turned(bpy.context.scene.objects[-1], 'X', -.62, (0, -.20, 1.36))
    # helmet: a shell, a chin that sticks out, a peak and goggles
    at = (0, .13, 1.74)
    ball(at, .165, 'paint', 1.05, 24)
    skin([[(math.sin(a) * .135 * w, at[1] + .02 + math.cos(a) * .20 * w, z) for a in [-1.5 + 3.0 * k / 10 for k in range(11)]] for z, w in ((1.60, .92), (1.65, 1.02), (1.70, .98))], 'white', .02)
    skin([[(math.sin(a) * .172, at[1] + math.cos(a) * .172, z) for a in [-1.05 + 2.1 * k / 10 for k in range(11)]] for z in (1.715, 1.80)], 'window', .012)
    skin([[(math.sin(a) * .177, at[1] + math.cos(a) * .177, z) for a in [-1.15 + 2.3 * k / 10 for k in range(11)]] for z in (1.80, 1.822)], 'black', .012)
    skin([[(-.12, at[1] + .06, 1.85), (0, at[1] + .11, 1.89), (.12, at[1] + .06, 1.85)], [(-.115, at[1] + .29, 1.87), (0, at[1] + .32, 1.89), (.115, at[1] + .29, 1.87)]], 'white', .014)


ALL = dict(moto=lambda: trio('moto', moto, 512, True, 256), moto_wheel=lambda: trio('moto_wheel', moto_wheel, 256, False, 128), moto_rider=lambda: trio('moto_rider', moto_rider, 256, False, 256))
if __name__ == '__main__':
    crew(ALL, __file__)
