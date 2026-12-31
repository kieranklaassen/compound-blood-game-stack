"""The pictures on the buttons and boards: drawn here as SVG, painted by Chromium, kept as small webp in assets/ui.
    python art/ui.py        all of them, and a sheet of them in art/ui_sheet.png (not kept)
"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'assets', 'ui')
INK = '#1B2126'
def g(name, a, b, x2=0, y2=1): return f'<linearGradient id="{name}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
DEFS = '<defs>' + ''.join([g('ye', '#FFE27A', '#F0A51C'), g('or', '#FF9A4A', '#D9541E'), g('re', '#FF7A66', '#B81F18'), g('bl', '#8AD0FF', '#1F6FC0'), g('gr', '#A6E07A', '#2C7A32'), g('st', '#F4F6F7', '#9AA4AB'), g('dk', '#5B666E', '#262D33'),
    g('br', '#B98350', '#6A4020'), g('sa', '#F4DDA4', '#C79C52'), g('wa', '#D6F3FF', '#4FB0E8'), g('wh', '#FFFFFF', '#CBD6DE'), g('pi', '#FFC2DA', '#E0609A'), g('fl', '#FFF3A0', '#FF6A1A'), g('pu', '#C7A2FF', '#6B3FC0'),
    '<radialGradient id="gl"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".45" stop-color="#FFD24A" stop-opacity=".75"/><stop offset="1" stop-color="#FFB020" stop-opacity="0"/></radialGradient>',
    '<radialGradient id="glb"><stop offset="0" stop-color="#E8F2FF"/><stop offset=".45" stop-color="#5A9BFF" stop-opacity=".75"/><stop offset="1" stop-color="#2F6BFF" stop-opacity="0"/></radialGradient>']) + '</defs>'
def p(d, fill='none', w=4, line=INK, more=''): return f'<path d="{d}" fill="{fill if fill == "none" or fill[0] == "#" else "url(#" + fill + ")"}" stroke="{line}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {more}/>'
def c(x, y, r, fill, w=4, line=INK): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill if fill == "none" or fill[0] == "#" else "url(#" + fill + ")"}" stroke="{line}" stroke-width="{w}"/>'
def r(x, y, w_, h, rx, fill, w=4, line=INK, more=''): return f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" rx="{rx}" fill="{fill if fill[0] == "#" else "url(#" + fill + ")"}" stroke="{line}" stroke-width="{w}" {more}/>'
def shine(d, w=3): return p(d, 'none', w, '#FFFFFF', 'opacity=".65"')
def tyre(x, y, R): return c(x, y, R, 'dk') + ''.join(f'<rect x="{x-R*.13}" y="{y-R-1.5}" width="{R*.26}" height="{R*.3}" fill="{INK}" transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 30)) + c(x, y, R*.55, 'st', 3) + c(x, y, R*.2, 'dk', 2)
def heap(x0, x1, y, h, fill): m = (x0+x1)/2; return p(f'M{x0} {y} Q{x0+(m-x0)*.45} {y-h*.55} {m-6} {y-h} Q{m+4} {y-h-3} {m+10} {y-h*.85} Q{x1-(x1-m)*.4} {y-h*.5} {x1} {y} Z', fill)
def dots(l, col, R=2.2): return ''.join(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{col}"/>' for x, y in l)
def arrow(x, y, a, col='ye', k=1.0): return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">' + p('M-7 16 L-7 -2 L-17 -2 L0 -20 L17 -2 L7 -2 L7 16 Z', col) + '</g>'
def drop(x, y, k=1, fill='wa'): return f'<g transform="translate({x} {y}) scale({k})">' + p('M0 -14 C6 -4 10 1 10 7 A10 10 0 0 1 -10 7 C-10 1 -6 -4 0 -14 Z', fill) + shine('M-5 8 A5 5 0 0 0 -1 12', 2.5) + '</g>'
LORRY = lambda bed: r(8, 62, 84, 8, 3, 'dk') + p('M66 62 L66 34 Q66 30 70 30 L82 30 Q86 30 88 34 L93 50 L93 64 L66 64 Z', 're') + p('M72 36 L81 36 L86 49 L72 49 Z', 'wa', 3) + bed + tyre(24, 74, 13) + tyre(78, 74, 13)
TOOT = p('M14 40 L30 40 L64 20 L64 76 L30 58 L14 58 Z', 'ye') + p('M64 16 Q76 48 64 80 Q56 48 64 16 Z', 'or') + r(8, 38, 10, 22, 4, 'dk') + shine('M32 45 L58 30') + p('M78 34 Q84 48 78 62 M87 26 Q97 48 87 70', 'none', 5, '#FFFFFF')
SUN = ''.join(f'<path d="M50 4 L56 18 L44 18 Z" fill="#FFC73A" stroke="{INK}" stroke-width="3" stroke-linejoin="round" transform="rotate({a} 50 50)"/>' for a in range(0, 360, 36)) + c(50, 50, 26, 'ye') + shine('M33 46 A18 18 0 0 1 46 33', 4) + c(42, 48, 3, INK, 0) + c(58, 48, 3, INK, 0) + p('M41 57 Q50 66 59 57', 'none', 3.5)
CLOUD = lambda y=0, f='wh': p(f'M22 {66+y} A16 16 0 0 1 24 {34+y} A22 22 0 0 1 66 {28+y} A18 18 0 0 1 80 {66+y} Z', f) + shine(f'M28 {44+y} A14 14 0 0 1 38 {30+y}', 4)
COW = c(50, 50, 24, 'wh') + p('M30 34 Q18 26 16 40 Q24 44 30 42 Z', 'dk', 3) + p('M70 34 Q82 26 84 40 Q76 44 70 42 Z', 'dk', 3) + p('M56 28 Q74 28 72 48 Q60 50 56 28 Z', '#33302E', 0) + r(35, 54, 30, 20, 10, 'pi', 3.5) + c(43, 64, 2.6, INK, 0) + c(57, 64, 2.6, INK, 0) + c(41, 46, 3.4, INK, 0) + c(60, 46, 3.4, '#FFFFFF', 0) + c(60, 46, 2, INK, 0)
DUCK = lambda: p('M18 60 Q30 66 40 56 Q30 46 36 34 A16 16 0 0 1 66 32 Q70 44 62 50 Q80 48 88 40 Q92 78 56 80 Q24 80 18 60 Z', 'ye') + p('M36 34 L20 38 L36 44 Z', 'or', 3.5) + c(47, 34, 3.6, INK, 0) + p('M52 60 Q64 56 72 62 Q66 72 54 70 Z', '#FFD85A', 3)
UMB = lambda y=0: p(f'M14 {50+y} A36 34 0 0 1 86 {50+y} Q77 {42+y} 68 {50+y} Q59 {42+y} 50 {50+y} Q41 {42+y} 32 {50+y} Q23 {42+y} 14 {50+y} Z', 're') + p(f'M50 {16+y} Q36 {28+y} 32 {50+y} Q41 {42+y} 50 {50+y} Q59 {42+y} 68 {50+y} Q64 {28+y} 50 {16+y} Z', 'wh', 3) + p(f'M50 {12+y} L50 {18+y}', 'none', 5)
BEACON = lambda f, gl: f'<circle cx="50" cy="42" r="48" fill="url(#{gl})"/>' + p('M28 66 L32 34 Q34 20 50 20 Q66 20 68 34 L72 66 Z', f) + p('M42 60 L44 34 Q46 28 52 28 L54 60 Z', '#FFFFFF', 0, INK, 'opacity=".55"') + r(20, 66, 60, 13, 5, 'dk') + r(28, 79, 44, 8, 3, '#262D33')
NOTE = p('M36 18 L84 8 L84 64 A14 11 -15 1 1 74 55 L74 28 L46 34 L46 76 A14 11 -15 1 1 36 67 Z', 'ye') + shine('M42 22 L78 14')
def star(x, y, R, f='ye'):
    import math; q = [(x + (R if k % 2 == 0 else R*.45)*math.sin(k*math.pi/5), y - (R if k % 2 == 0 else R*.45)*math.cos(k*math.pi/5)) for k in range(10)]
    return p('M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in q) + ' Z', f, 3)
def flake(): return ''.join(f'<g transform="rotate({a} 50 50)">' + p('M50 50 L50 10 M50 22 L40 14 M50 22 L60 14 M50 34 L42 28 M50 34 L58 28', 'none', 9) + p('M50 50 L50 10 M50 22 L40 14 M50 22 L60 14 M50 34 L42 28 M50 34 L58 28', 'none', 4.5, '#CDEBFF') + '</g>' for a in range(0, 360, 60)) + c(50, 50, 6, 'wh', 3)
SCOOP = p('M20 26 L52 30 L60 60 Q40 74 22 62 L14 46 Z', 'ye') + p('M22 62 L18 70 M32 67 L29 76 M43 68 L42 77 M54 64 L56 73', 'none', 5) + shine('M22 34 L46 37')
ICONS = dict(
    zand=heap(4, 96, 86, 58, 'sa') + dots([(30, 76), (48, 60), (62, 74), (44, 78), (74, 80), (52, 44)], '#A87B34', 2.6),
    stenen=p('M8 88 L14 62 L34 54 L52 68 L50 88 Z', 'st') + p('M46 88 L52 60 L74 52 L94 70 L92 88 Z', 'st') + p('M30 58 L38 34 L62 30 L74 54 L52 66 Z', 'st') + shine('M42 40 L58 36'),
    pompoen=p('M50 32 L46 14 L60 8', 'none', 9) + p('M50 32 L47 15 L58 10', 'none', 4, '#5FB04A') + ''.join(f'<ellipse cx="{x}" cy="60" rx="{a}" ry="32" fill="url(#or)" stroke="{INK}" stroke-width="4"/>' for x, a in ((24, 19), (76, 19), (36, 19), (64, 19), (50, 16))) + shine('M30 40 A18 24 0 0 0 26 62'),
    eend=DUCK(), baal=c(50, 52, 40, 'ye') + ''.join(c(50, 52, x, 'none', 3, '#B8730C') for x in (30, 20, 10)) + shine('M20 40 A32 32 0 0 1 40 22', 4),
    laden=heap(6, 72, 88, 32, 'sa') + dots([(24, 78), (38, 70), (50, 80), (34, 84), (58, 82)], '#A87B34') + f'<g transform="translate(6 -14)">{SCOOP}</g>' + p('M62 20 L94 8', 'none', 9) + p('M62 20 L94 8', 'none', 4, '#F0A51C') + arrow(84, 54, 0, 'gr', .9),
    storten=LORRY(p('M6 60 L18 16 L64 34 L54 60 Z', 'ye') + shine('M20 24 L56 38')) + heap(0, 26, 92, 22, 'sa'),
    ploegen=p('M4 84 Q14 66 24 84 Q34 66 44 84 Q54 66 64 84 Q74 66 84 84 Q90 72 98 84 L98 94 L4 94 Z', 'br') + p('M12 26 L90 26', 'none', 11) + p('M12 26 L90 26', 'none', 5, '#D9541E') + ''.join(p(f'M{x} 28 Q{x-4} 52 {x+16} 70 Q{x+2} 74 {x-10} 62 Q{x-8} 44 {x-6} 28 Z', 'st', 3.5) for x in (24, 50, 76)),
    spuiten=p('M10 40 Q10 26 24 26 L58 26 Q72 26 72 40 L72 50 Q72 62 58 62 L24 62 Q10 62 10 50 Z', 'gr') + shine('M20 36 L54 36') + tyre(40, 72, 14) + p('M72 46 L82 42', 'none', 7) + dots([(88, 40), (94, 32), (92, 50), (98, 44), (90, 60), (97, 58)], '#6B4A1C', 4),
    maaien=p('M2 90 L8 60 L12 90 L18 56 L24 90 L32 62 L36 90 L98 90', 'gr', 3.5) + r(34, 48, 52, 20, 5, 're') + tyre(46, 74, 9) + tyre(78, 74, 9) + p('M80 48 L94 18', 'none', 7) + dots([(28, 46), (20, 36), (32, 34), (14, 48)], '#7FC04A', 4) + p('M18 82 L36 76', 'st', 5, '#C7D0D6'),
    graan=p('M28 94 Q38 60 50 20', 'none', 4.5) + ''.join(p(f'M{x} {y} q-14 -4 -16 -18 q14 2 16 18 Z', 'ye', 3) + p(f'M{x} {y} q14 0 20 -12 q-14 -4 -20 12 Z', 'ye', 3) for x, y in ((36, 66), (41, 52), (46, 38))) + p('M50 24 q-6 -14 2 -20 q8 8 -2 20 Z', 'ye', 3) + arrow(82, 58, 180, 'or', .95),
    graven=p('M52 42 L84 12', 'none', 12) + p('M52 42 L84 12', 'none', 6, '#F0A51C') + f'<g transform="translate(6 4)">{SCOOP}</g>' + p('M2 78 L26 78 Q34 94 52 92 Q68 92 74 78 L98 78 L98 97 L2 97 Z', 'br') + dots([(12, 88), (86, 87), (80, 92)], '#4A2A12'),
    springen=p('M10 88 L90 88', 'none', 6) + p('M22 86 L34 78 L22 70 L34 62 M78 86 L66 78 L78 70 L66 62', 'none', 5, '#9AA4AB') + p('M22 86 L34 78 L22 70 L34 62 M78 86 L66 78 L78 70 L66 62', 'none', 2) + arrow(50, 38, 0, 'ye', 1.5),
    blussen=p('M54 94 Q26 92 30 64 Q34 50 44 46 Q42 56 50 58 Q50 38 64 26 Q62 44 76 56 Q88 72 78 86 Q70 95 54 94 Z', 'fl') + p('M54 90 Q42 86 46 72 Q50 66 56 62 Q58 74 66 76 Q68 88 54 90 Z', '#FFF3A0', 0) + drop(20, 24, 1.1) + drop(40, 20, .8) + drop(16, 52, .8),
    frezen=p('M2 82 Q14 70 26 82 Q38 70 50 82 Q62 70 74 82 Q86 70 98 82 L98 96 L2 96 Z', 'br') + c(50, 48, 14, 'dk') + ''.join(f'<g transform="rotate({a} 50 48)">' + p('M50 34 L50 18 L60 14 L56 34 Z', 'st', 3) + '</g>' for a in range(0, 360, 60)) + c(50, 48, 5, 'ye', 3),
    instappen=r(8, 56, 84, 26, 5, 'gr') + tyre(28, 86, 10) + tyre(72, 86, 10) + f'<g transform="translate(18 -4) scale(.62)">{COW}</g>' + arrow(80, 30, 180, 'ye', .95),
    uitstappen=r(8, 56, 84, 26, 5, 'gr') + tyre(28, 86, 10) + tyre(72, 86, 10) + f'<g transform="translate(18 -8) scale(.62)">{COW}</g>' + arrow(80, 30, 90, 'ye', .95),
    ophijsen=p('M50 4 L50 34', 'none', 5) + p('M50 34 L50 44 Q62 46 60 56 Q56 64 48 58', 'none', 9) + p('M50 34 L50 44 Q62 46 60 56 Q56 64 48 58', 'none', 4, '#F0A51C') + f'<g transform="translate(19 44) scale(.60)">{COW}</g>' + arrow(86, 40, 0, 'gr', .95),
    parachute=UMB(-4) + p('M50 46 L50 58', 'none', 5) + f'<g transform="translate(20 42) scale(.60)">{COW}</g>',
    schepnet=p('M94 6 L62 38', 'none', 10) + p('M94 6 L62 38', 'none', 5, '#B98350') + p('M24 44 Q28 84 48 84 Q66 80 66 44 Z', '#DCEBF2', 3.5, INK, 'opacity=".9"') + p('M32 48 L46 82 M44 48 L52 80 M56 48 L40 80 M27 58 L64 58 M31 70 L60 70', 'none', 2, '#6C8794') + f'<g transform="translate(20 14) scale(.52)">{DUCK()}</g>' + p('M22 44 Q44 54 68 44', 'none', 6, '#F0A51C') + p('M2 92 Q14 84 26 92 Q38 84 50 92 Q62 84 74 92 Q86 84 98 92', 'none', 5, '#4FB0E8'),
    uitladen=r(4, 66, 92, 12, 3, 'br') + p('M16 78 L16 96 M50 78 L50 96 M84 78 L84 96', 'none', 7) + f'<g transform="translate(8 6) scale(.76)">{DUCK()}</g>' + arrow(86, 38, 90, 'gr', .7),
    raketstart=p('M50 2 Q70 22 68 58 L32 58 Q30 22 50 2 Z', 're') + p('M32 44 L18 66 L32 62 Z', 'dk') + p('M68 44 L82 66 L68 62 Z', 'dk') + c(50, 34, 8.5, 'wa', 4) + p('M36 60 L64 60 L60 68 L40 68 Z', 'st', 3.5) + p('M40 68 Q34 82 50 98 Q66 82 60 68 Z', 'fl', 3.5),
    koprol=p('M22 66 A32 32 0 1 1 60 80', 'none', 13) + p('M22 66 A32 32 0 1 1 60 80', 'none', 6, '#FFC73A') + p('M64 66 L46 80 L66 94 Z', 'ye') + f'<g transform="translate(28 22) scale(.44) rotate(35 50 50)">' + p('M50 2 Q70 22 68 58 L32 58 Q30 22 50 2 Z', 're', 6) + c(50, 34, 8.5, 'wa', 5) + '</g>',
    klok=p('M50 6 L50 16', 'none', 10) + p('M50 14 Q30 16 28 42 Q26 62 12 74 L88 74 Q74 62 72 42 Q70 16 50 14 Z', 'ye') + r(10, 72, 80, 9, 4, 'or') + c(50, 87, 8, 'dk') + shine('M36 34 Q38 24 46 22', 4) + p('M8 40 Q2 52 8 62 M92 40 Q98 52 92 62', 'none', 5, '#FFFFFF'),
    schuiven=p('M4 90 Q20 60 46 74 Q60 82 60 92 Z', 'sa') + p('M34 34 Q50 52 40 88 L52 90 Q62 54 46 32 Z', 'ye') + r(56, 46, 36, 22, 5, 'ye') + r(62, 24, 20, 24, 4, 'wa') + r(52, 68, 44, 20, 10, 'dk') + c(62, 78, 5, 'st', 2.5) + c(86, 78, 5, 'st', 2.5) + dots([(20, 80), (32, 78), (44, 84)], '#A87B34'),
    asfalt=p('M2 76 L98 76 L98 94 L2 94 Z', 'dk') + p('M2 85 L98 85', 'none', 3, '#8C979F', 'stroke-dasharray="6 7"') + r(38, 34, 50, 26, 5, 'ye') + p('M8 28 L40 40 L40 60 L22 60 Z', 'ye') + p('M12 28 Q24 14 38 38 Z', 'dk') + r(80, 58, 18, 16, 3, 'or') + r(32, 58, 44, 16, 8, 'dk') + p('M14 14 Q20 8 14 2 M28 12 Q34 6 28 0', 'none', 4, '#FFFFFF'),
    walsen=r(30, 30, 42, 24, 5, 'ye') + r(40, 10, 26, 6, 3, 'ye') + p('M44 16 L44 30 M62 16 L62 30', 'none', 5) + c(24, 64, 20, 'st', 4) + c(24, 64, 6, 'dk', 3) + c(78, 64, 20, 'st', 4) + c(78, 64, 6, 'dk', 3) + r(2, 84, 96, 12, 3, 'dk'),
    strepen=p('M26 4 L74 4 L96 96 L4 96 Z', 'dk') + ''.join(p(d, 'wh', 2.5) for d in ('M48 8 L52 8 L53 22 L47 22 Z', 'M46.5 32 L53.5 32 L55 50 L45 50 Z', 'M44.5 62 L55.5 62 L57.5 88 L42.5 88 Z')) + p('M30 8 L14 92 M70 8 L86 92', 'none', 3.5, '#FFFFFF'),
    wissel=p('M14 44 A37 37 0 0 1 80 28', 'none', 15) + p('M86 56 A37 37 0 0 1 20 72', 'none', 15) + p('M14 44 A37 37 0 0 1 80 28', 'none', 8, '#FFC73A') + p('M86 56 A37 37 0 0 1 20 72', 'none', 8, '#5FB04A') + p('M92 8 L90 40 L62 26 Z', 'ye') + p('M8 92 L10 60 L38 74 Z', 'gr') + r(36, 42, 28, 16, 4, 'or', 3.5) + c(43, 60, 5, 'dk', 2.5) + c(57, 60, 5, 'dk', 2.5),
    klinkers=''.join(r(x, y, 26, 14, 2, f, 3) for x, y, f in ((4, 10, 're'), (34, 10, 'or'), (64, 10, 're'), (18, 28, 'or'), (48, 28, 're'), (4, 46, 'or'), (34, 46, 're'), (64, 46, 'or'), (18, 64, 're'), (48, 64, 'or'), (4, 82, 're'), (34, 82, 'or'), (64, 82, 're'))),
    sneeuwschuif=p('M2 92 Q8 64 26 58 Q46 62 44 92 Z', 'wh') + p('M30 28 Q48 50 38 90 L50 92 Q62 56 44 24 Z', 'or') + p('M48 66 L62 66', 'none', 7) + r(56, 46, 38, 22, 5, 'gr') + r(66, 20, 22, 28, 4, 'wa') + c(66, 78, 12, 'dk', 3) + c(90, 80, 9, 'dk', 3) + ''.join(c(x, y, 3.5, 'wh', 2) for x, y in ((14, 20), (26, 40), (8, 46))),
    toeter=TOOT, stop=p('M34 8 L66 8 L92 34 L92 66 L66 92 L34 92 L8 66 L8 34 Z', 're') + p('M38 16 L62 16 L84 38 L84 62 L62 84 L38 84 L16 62 L16 38 Z', 'none', 3, '#FFFFFF') + r(32, 32, 36, 36, 5, 'wh', 3),
    zwaailicht=BEACON('or', 'gl'), sirene=BEACON('bl', 'glb') + p('M10 28 L20 34 M6 48 L17 48 M90 28 L80 34 M94 48 L83 48', 'none', 5, '#FFFFFF'),
    huis=p('M8 46 L50 12 L92 46 L92 90 L8 90 Z', 're') + p('M4 46 L50 9 L96 46', 'none', 9) + p('M4 46 L50 9 L96 46', 'none', 4, '#E8ECEE') + r(26, 52, 48, 38, 2, 'st') + p('M26 62 L74 62 M26 72 L74 72 M26 81 L74 81', 'none', 3) + p('M42 28 A9 9 0 0 1 58 28 L52 33 L52 43 L48 43 L48 33 Z', 'ye', 3),
    doel=p('M24 6 L24 94', 'none', 9) + p('M24 6 L24 94', 'none', 4, '#E8ECEE') + r(26, 10, 60, 42, 2, 'wh') + ''.join(f'<rect x="{28+14*i}" y="{12+13*j}" width="14" height="13" fill="{INK}"/>' for i in range(4) for j in range(3) if (i+j) % 2 == 0) + p('M8 94 L42 94', 'none', 6),
    noot=NOTE, noot_uit=f'<g opacity=".55">{NOTE}</g>' + p('M12 12 L90 90', 'none', 12) + p('M12 12 L90 90', 'none', 6, '#FF5A44'),
    zon=SUN, wolken=f'<g transform="translate(18 -14) scale(.72)">{SUN}</g>' + CLOUD(16), regen=CLOUD(-6, 'st') + drop(28, 78, .85) + drop(50, 84, .85) + drop(72, 78, .85),
    onweer=CLOUD(-8, 'dk') + p('M54 46 L34 74 L48 74 L40 98 L70 66 L54 66 L62 46 Z', 'ye'), sneeuw=flake(),
    slang=p('M92 18 L58 34', 'none', 15) + p('M92 18 L58 34', 'none', 8, '#F0A51C') + p('M70 34 L78 56', 'none', 10) + p('M60 26 L48 34 L54 44 L66 38 Z', 'dk') + p('M46 40 L4 44 L12 82 L50 46 Z', 'wa', 3) + dots([(14, 56), (22, 66), (30, 52), (10, 70)], '#FFFFFF', 3.4) + p('M80 56 Q88 86 60 90 Q40 92 34 84', 'none', 9) + p('M80 56 Q88 86 60 90 Q40 92 34 84', 'none', 4, '#2C7A32'),
    wasstraat=r(6, 10, 88, 16, 4, 'ye') + r(6, 20, 14, 74, 3, 'st') + r(80, 20, 14, 74, 3, 'st') + r(22, 30, 14, 58, 7, 'bl') + r(64, 30, 14, 58, 7, 'bl') + p('M22 40 L36 36 M22 52 L36 48 M22 64 L36 60 M22 76 L36 72 M64 40 L78 36 M64 52 L78 48 M64 64 L78 60 M64 76 L78 72', 'none', 3, '#FFFFFF') + c(50, 80, 9, 'wh', 3) + c(44, 62, 6, 'wh', 3) + c(56, 48, 5, 'wh', 3),
    stuur=c(50, 50, 42, 'none', 15) + c(50, 50, 42, 'none', 8, '#5B666E') + p('M50 50 L12 42 M50 50 L88 42 M50 50 L50 90', 'none', 14) + p('M50 50 L12 42 M50 50 L88 42 M50 50 L50 90', 'none', 7, '#9AA4AB') + c(50, 50, 14, 'or'),
    knip=r(6, 24, 86, 62, 11, 'br') + p('M6 42 L92 42', 'none', 3) + r(62, 46, 34, 22, 8, '#8A5A30') + c(74, 57, 5, 'ye', 3) + p('M14 24 L70 8 L78 24 Z', 'gr', 3.5) + p('M12 78 L86 78', 'none', 2.5, '#E8C08A', 'stroke-dasharray="6 5"'),
    munt=c(50, 50, 42, 'ye', 5) + c(50, 50, 32, 'none', 3, '#B8730C') + p('M64 34 A20 20 0 1 0 64 66 M28 44 L56 44 M28 56 L54 56', 'none', 7, '#9A5C06'),
    modder=p('M50 8 C66 34 82 48 82 66 A32 28 0 0 1 18 66 C18 48 34 34 50 8 Z', 'br') + shine('M30 66 A18 18 0 0 0 42 82', 4) + c(24, 22, 6, 'br', 3) + c(80, 26, 7, 'br', 3), schoon=star(50, 52, 40) + star(84, 18, 14, 'wh') + star(16, 24, 11, 'wh'),
    verf=r(20, 34, 48, 56, 6, 'st') + p('M20 48 Q28 60 34 48 L34 70 Q40 78 44 66 L44 50 Q56 62 68 48 L68 38 L20 38 Z', 're', 3.5) + p('M20 34 Q44 2 68 34', 'none', 4) + p('M64 30 L90 8', 'none', 9) + p('M64 30 L90 8', 'none', 4, '#B98350') + p('M50 48 L66 24 L76 34 L58 54 Z', 're', 3.5),
    velg=c(50, 50, 42, 'dk') + c(50, 50, 31, 'st') + ''.join(f'<g transform="rotate({a} 50 50)">' + p('M46 40 L42 22 L58 22 L54 40 Z', 'dk', 2.5) + '</g>' for a in range(0, 360, 60)) + c(50, 50, 10, 'ye', 3), band=tyre(50, 50, 43),
    voor=p('M94 78 L60 34', 'none', 13) + p('M94 78 L60 34', 'none', 7, '#D9541E') + p('M12 34 L56 28 L62 66 L30 80 L6 64 Z', 'ye') + p('M8 64 L4 72 M20 72 L16 81 M30 79 L28 88', 'none', 5) + shine('M18 42 L48 37'),
    achter=p('M2 58 L16 58', 'none', 7) + p('M14 30 L94 30 L88 64 L20 64 Z', 'ye') + p('M34 31 L36 63 M54 31 L54 63 M74 31 L72 63', 'none', 3) + tyre(48, 76, 14) + tyre(74, 76, 14),
    lampen=p('M8 26 Q8 14 22 14 Q52 16 52 50 Q52 84 22 86 Q8 86 8 74 Z', 'st') + p('M34 20 Q52 26 52 50 Q52 74 34 80 Q42 50 34 20 Z', 'ye') + p('M62 28 L94 16 M64 44 L98 40 M64 58 L98 62 M62 74 L94 86', 'none', 8) + p('M62 28 L94 16 M64 44 L98 40 M64 58 L98 62 M62 74 L94 86', 'none', 4, '#FFE27A'),
    lading=LORRY(p('M6 40 L62 40 L60 62 L10 62 Z', 'ye') + '') + f'<g transform="translate(0 -10)">{heap(10, 58, 49, 22, "sa")}</g>', kieper=LORRY(p('M6 60 L18 16 L64 34 L54 60 Z', 'ye') + shine('M20 24 L56 38')),
    pijp=p('M20 92 L20 34 Q20 16 40 16 L78 16 L78 34', 'none', 20) + p('M20 92 L20 34 Q20 16 40 16 L78 16 L78 34', 'none', 12, '#5FB04A') + dots([(72, 44), (80, 46), (76, 56), (84, 60), (70, 64), (78, 72), (72, 82), (84, 80)], '#F0B53A', 4),
    giek=p('M8 90 L22 30 L70 16 L92 58', 'none', 19) + p('M8 90 L22 30 L70 16 L92 58', 'none', 11, '#F0A51C') + c(22, 30, 7, 'dk', 3) + c(70, 16, 7, 'dk', 3) + p('M24 74 L50 26', 'none', 8) + p('M24 74 L50 26', 'none', 3.5, '#DCE4E8'),
    rups=r(6, 28, 88, 46, 23, 'dk', 5) + ''.join(p(f'M{x} 25 L{x} 32 M{x} 70 L{x} 77', 'none', 6) for x in range(20, 86, 11)) + c(28, 51, 13, 'st', 3.5) + c(72, 51, 13, 'st', 3.5) + c(50, 58, 8, 'st', 3),
    dak=p('M10 42 Q50 14 90 42 L90 50 L10 50 Z', 're') + p('M20 50 L26 92 M80 50 L74 92', 'none', 6) + shine('M24 38 Q48 24 70 32'), ogen=c(31, 50, 24, 'wh') + c(69, 50, 24, 'wh') + c(37, 54, 10, INK, 0) + c(63, 54, 10, INK, 0) + c(34, 50, 3.6, '#FFFFFF', 0) + c(60, 50, 3.6, '#FFFFFF', 0),
    hoed=p('M50 6 L80 84 Q50 96 20 84 Z', 'pu') + dots([(48, 38), (38, 62), (60, 58), (50, 78), (66, 76)], '#FFE27A', 5) + c(50, 9, 8, 'ye', 3), straal=p('M4 62 L36 48 L44 66 L12 80 Z', 're') + p('M42 52 Q70 16 98 28 Q80 34 78 48 Q66 44 46 62 Z', 'wa', 3.5) + drop(86, 62, .7) + drop(70, 74, .7) + drop(94, 80, .6),
    neus=c(50, 52, 30, 're') + shine('M34 46 A18 18 0 0 1 46 32', 5) + p('M16 26 L28 32 M84 26 L72 32 M50 4 L50 14', 'none', 5, '#FFFFFF'), wagon=p('M8 32 L92 32 L88 66 L12 66 Z', 'gr') + p('M30 33 L31 65 M50 33 L50 65 M70 33 L69 65', 'none', 3) + p('M2 68 L98 68', 'none', 6) + tyre(30, 78, 11) + tyre(70, 78, 11),
    fluit=r(34, 36, 32, 40, 6, 'ye') + r(28, 74, 44, 12, 4, 'dk') + p('M34 36 Q50 16 66 36 Z', 'st') + CLOUD(0, 'wh').replace('M22', 'M22') .join(['<g transform="translate(26 -14) scale(.62)">', '</g>']) + p('M6 30 Q16 24 14 14 M4 46 Q12 44 18 38', 'none', 4.5, '#FFFFFF'),
    wieken=p('M50 50 L4 38 L4 46 Z', 'dk', 3) + p('M50 50 L96 38 L96 46 Z', 'dk', 3) + p('M50 50 L22 14 L30 10 Z', 'dk', 3) + p('M50 50 L78 14 L70 10 Z', 'dk', 3) + r(44, 48, 12, 34, 3, 'st') + c(50, 48, 10, 'or') + r(26, 80, 48, 12, 5, 'bl'),
    vlag=p('M18 6 L18 96', 'none', 9) + p('M18 6 L18 96', 'none', 4, '#B98350') + p('M20 12 Q44 2 62 14 Q78 24 94 14 L94 58 Q78 68 62 58 Q44 46 20 58 Z', 'dk') + c(56, 32, 10, 'wh', 2.5) + c(52, 32, 2.6, INK, 0) + c(60, 32, 2.6, INK, 0) + r(51, 39, 10, 6, 2, 'wh', 2) + p('M40 50 L72 46 M40 44 L72 52', 'none', 4, '#FFFFFF'),
    vlam=p('M50 96 Q16 90 22 56 Q28 40 38 34 Q38 46 46 50 Q46 24 62 6 Q62 28 76 44 Q90 62 80 82 Q70 96 50 96 Z', 'fl') + p('M50 92 Q34 86 38 68 Q44 60 50 56 Q54 68 62 70 Q66 88 50 92 Z', '#FFF6B8', 0),
    pet=c(50, 52, 34, 'wh') + p('M14 46 Q16 10 50 10 Q84 10 86 46 Q50 34 14 46 Z', 'or') + p('M8 48 Q50 30 92 48 Q50 42 8 48 Z', 'dk') + c(38, 56, 3.6, INK, 0) + c(62, 56, 3.6, INK, 0) + p('M36 68 Q50 80 64 68', 'none', 4))
def bolt(x, y): return c(x, y, 3.4, 'st', 1.6) + p(f'M{x-1.8} {y-1.8} L{x+1.8} {y+1.8}', 'none', 1.3)
def tile(w, h, rim, face, edge):
    return (w, h, r(3, 5, w - 6, h - 8, 22, '#0F1418', 0) + r(3, 2, w - 6, h - 10, 22, rim, 3.5) + r(9, 8, w - 18, h - 22, 17, face, 2, edge) + ''.join(bolt(x, y) for x in (17, w - 17) for y in (16, h - 22)))
def sign(edge, face):
    return (400, 105, p('M14 12 L352 12 L390 55 L352 100 L14 100 Z', '#0F1418', 10, '#0F1418') + p('M14 9 L352 9 L388 52 L352 95 L14 95 Z', edge, 10, edge) + p('M18 14 L349 14 L380 52 L349 90 L18 90 Z', face, 3, face) + shine('M24 17 L340 17', 3))
PLATES = dict(   # name: (wide, high, what)
    plaat=tile(194, 175, 'dk', '#333C43', '#6F7C86'), plaat_geel=tile(194, 175, 'ye', '#FFC43C', '#FFF0B0'),
    top=tile(194, 145, 'dk', '#333C43', '#6F7C86'), top_groen=tile(194, 145, 'gr', '#2F8A38', '#BDF09A'), top_blauw=tile(194, 145, 'bl', '#2A7CC8', '#BFE4FF'),
    koop=tile(420, 105, 'ye', '#FFC43C', '#FFF0B0'),
    rond=(110, 110, r(2, 4, 106, 105, 24, '#0F1418', 0) + r(2, 1, 106, 104, 24, 'dk', 3.5) + r(8, 7, 94, 92, 18, '#333C43', 2, '#6F7C86')),
    rond_aan=(110, 110, r(2, 4, 106, 105, 24, '#0F1418', 0) + r(2, 1, 106, 104, 24, 'ye', 3.5) + r(8, 7, 94, 92, 18, '#FFB52A', 2, '#FFF0B0')),
    # a signpost: blue to the workshop, yellow to the work
    bord=sign('#F6F8FA', 'bl'), bord_geel=sign(INK, 'ye'),
    # the housing of the large button, with warning stripes
    werkknop=(260, 190, '<clipPath id="k"><rect x="5" y="4" width="250" height="178" rx="30"/></clipPath>' + r(5, 8, 250, 178, 30, '#0F1418', 0) + '<g clip-path="url(#k)">' + '<rect width="260" height="190" fill="#FFC22E"/>' + ''.join(f'<path d="M{x} 0 L{x+26} 0 L{x-164} 190 L{x-190} 190 Z" fill="{INK}"/>' for x in range(0, 480, 52)) + '</g>' + f'<rect x="5" y="4" width="250" height="178" rx="30" fill="none" stroke="{INK}" stroke-width="5"/>' + r(20, 18, 220, 150, 24, '#8E2C0C', 4) + r(20, 16, 220, 142, 24, 'or', 4) + shine('M44 27 L212 27', 6)),
    werkknop_aan=(260, 190, '<clipPath id="k"><rect x="5" y="4" width="250" height="178" rx="30"/></clipPath>' + r(5, 8, 250, 178, 30, '#0F1418', 0) + '<g clip-path="url(#k)">' + '<rect width="260" height="190" fill="#FFC22E"/>' + ''.join(f'<path d="M{x} 0 L{x+26} 0 L{x-164} 190 L{x-190} 190 Z" fill="{INK}"/>' for x in range(0, 480, 52)) + '</g>' + f'<rect x="5" y="4" width="250" height="178" rx="30" fill="none" stroke="{INK}" stroke-width="5"/>' + r(20, 24, 220, 144, 24, 'ye', 4) + shine('M44 35 L212 35', 5)),
    beurs=(250, 96, r(3, 5, 244, 88, 24, '#0F1418', 0) + r(3, 2, 244, 86, 24, 'br', 4) + r(10, 9, 230, 72, 18, '#7A4C28', 2.5, '#E8C08A', 'stroke-dasharray="8 6"')),
    toets=(100, 100, r(4, 8, 92, 90, 18, '#8C979F', 4) + r(4, 3, 92, 82, 18, 'wh', 4) + r(13, 8, 74, 66, 12, '#F6F9FB', 0)),
    toets_lang=(210, 100, r(4, 8, 202, 90, 18, '#8C979F', 4) + r(4, 3, 202, 82, 18, 'wh', 4) + r(13, 8, 184, 66, 12, '#F6F9FB', 0)))
jobs = []
for n, s in ICONS.items(): jobs.append(dict(name=n, w=100, h=100, k=1.44, svg=s))
for n, (w, h, s) in PLATES.items(): jobs.append(dict(name=n, w=w, h=h, k=1.5, svg=s))
os.makedirs(OUT, exist_ok=True); T = tempfile.mkdtemp()
for j in jobs: j['svg'] = f'<svg xmlns="http://www.w3.org/2000/svg" width="{j["w"]*j["k"]}" height="{j["h"]*j["k"]}" viewBox="0 0 {j["w"]} {j["h"]}">{DEFS}{j["svg"]}</svg>'; j['out'] = f'{T}/{j["name"]}.png'
json.dump(jobs, open(f'{T}/jobs.json', 'w'))
open(f'{T}/a.cjs', 'w').write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();for(const j of require(process.argv[2])){await p.setViewportSize({width:Math.ceil(j.w*j.k),height:Math.ceil(j.h*j.k)});await p.setContent('<style>*{margin:0}body{background:transparent}svg{display:block}</style>'+j.svg);await p.screenshot({path:j.out,omitBackground:true})}await b.close()})()""")
subprocess.run(['node', f'{T}/a.cjs', f'{T}/jobs.json'], check=True)
from PIL import Image
total = 0; sheet = Image.new('RGB', (1500, 1150), '#7F9A6A'); x = y = 6; row = 0
for j in jobs:
    im = Image.open(j['out']).convert('RGBA'); f = f'{OUT}/{j["name"]}.webp'; im.save(f, 'WEBP', quality=82, method=6); total += os.path.getsize(f)
    if x + im.width > 1494: x = 6; y += row + 6; row = 0
    sheet.paste(im, (x, y), im); x += im.width + 6; row = max(row, im.height)
sheet.save(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'ui_sheet.png')); print(len(jobs), 'pictures,', total, 'bytes')
