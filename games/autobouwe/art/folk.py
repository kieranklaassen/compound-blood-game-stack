"""Who lives in the world and what stands about in it: python art/folk.py [name ...]. Small models without pictures, their colours in
their corners. People and animals are parts that the game hangs on each other and moves (game/folk.blood); each part has its origin
where it turns. x right, y ahead, z up, metres."""
import json, math, os, struct, sys
import bpy, bmesh
import numpy as np
from mathutils import Vector, noise
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
TAU = math.tau
C = dict(white=0xF4F1E8, wool=0xEDE6D6, black=0x1E1D1F, skin=0xE9B08C, rosy=0xE58E78, pink=0xE8A09A, grey=0xB9B8B4, dark=0x34302E, boot=0x23262A, red=0xC8281E, orange=0xEA6A1C, yellow=0xF0B624, green=0x2F7A3A,
         blue=0x2C5FA8, straw=0xD9B566, wood=0x8A6A45, brown=0x7A4E2C, horn=0xD8CBA8, hoof=0x3A332C, dung=0x5A4022, steel=0x9BA1A6, beard=0xF2EEE4, cream=0xF5E2B8, waffle=0xD69A4E, mouth=0x8A2E2A, hair=0xD6D3CE, plain=0xFFFFFF, sky=0x8FC4DE, lilac=0xB79AD0)


def lin(h):
    return tuple((((h >> s) & 255) / 255) ** 2.2 for s in (16, 8, 0))


class Shape:
    """Soft lumps that grow together, and hard things beside them. The colour of a corner is that of the lump it lies in."""
    def __init__(self):
        self.soft, self.hard = [], []

    def ball(self, at, size, color, turn=(0, 0, 0)):
        size = (size,) * 3 if isinstance(size, (int, float)) else size
        self.soft.append((Vector(at), Vector(size), color, turn)); return self

    def limb(self, a, b, ra, rb, color):
        a, b = Vector(a), Vector(b)
        for k in range(9):
            t = k / 8; r = ra + (rb - ra) * t
            self.ball(a.lerp(b, t), r, color)
        return self

    def add(self, verts, faces, color, smooth=True):
        self.hard.append((verts, faces, color, smooth)); return self

    def egg(self, at, size, color, n=10):
        size = (size,) * 3 if isinstance(size, (int, float)) else size
        v, f = [], []
        for i in range(n + 1):
            for k in range(n * 2):
                a, b = math.pi * i / n, TAU * k / (n * 2)
                v.append((at[0] + math.sin(a) * math.cos(b) * size[0], at[1] + math.sin(a) * math.sin(b) * size[1], at[2] + math.cos(a) * size[2]))
        for i in range(n):
            for k in range(n * 2):
                m = (k + 1) % (n * 2); f.append((i * n * 2 + k, (i + 1) * n * 2 + k, (i + 1) * n * 2 + m, i * n * 2 + m))
        return self.add(v, f, color)

    def turned(self, rows, color, sides=20, at=(0, 0, 0), smooth=True):
        """(radius, height) rows turned about z."""
        v = [(at[0] + r * math.cos(TAU * k / sides), at[1] + r * math.sin(TAU * k / sides), at[2] + z) for r, z in rows for k in range(sides)]
        f = [(i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k) for i in range(len(rows) - 1) for k in range(sides)]
        f += [tuple(reversed(range(sides))), tuple(range(len(v) - sides, len(v)))]
        return self.add(v, f, color, smooth)

    def rod(self, a, b, ra, color, rb=None, sides=10):
        a, b = Vector(a), Vector(b); way = (b - a).normalized(); side = way.orthogonal().normalized(); up = way.cross(side)
        v = [p + side * math.cos(TAU * k / sides) * r + up * math.sin(TAU * k / sides) * r for p, r in ((a, ra), (b, ra if rb is None else rb)) for k in range(sides)]
        f = [(k, (k + 1) % sides, sides + (k + 1) % sides, sides + k) for k in range(sides)] + [tuple(reversed(range(sides))), tuple(range(sides, sides * 2))]
        return self.add(v, f, color)

    def box(self, at, size, color, taper=1.0, bevel=.012):
        (x, y, z), (w, d, h) = at, [s / 2 for s in size]
        v = [(x + a * w * (taper if s > 0 else 1), y + b * d * (taper if s > 0 else 1), z + s * h) for s in (-1, 1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        self.hard.append((v, f, color, bevel)); return self


def corners(bm, color):
    """Triangles with their own normals where an edge is sharp."""
    mesh = bpy.data.meshes.new('t'); bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(mesh)
    mesh.set_sharp_from_angle(angle=math.radians(42)) if hasattr(mesh, 'set_sharp_from_angle') else None
    for p in mesh.polygons: p.use_smooth = True
    out = []
    norms = mesh.corner_normals
    for p in mesh.polygons:
        for li in p.loop_indices:
            v = mesh.vertices[mesh.loops[li].vertex_index].co
            out.append((tuple(v), tuple(norms[li].vector), color(v)))
    bpy.data.meshes.remove(mesh)
    return out


def build(name, s, grain=.02, faces=1400, spots=None):
    """Writes assets/NAME.glb. `spots(place, colour name)` may change a colour."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    rows = []
    if s.soft:
        bm = bmesh.new()
        for at, size, _, turn in s.soft:
            from mathutils import Matrix, Euler
            m = Matrix.Translation(at) @ Euler(turn).to_matrix().to_4x4() @ Matrix.Diagonal((*size, 1))
            bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1, matrix=m)
        mesh = bpy.data.meshes.new('soft'); bm.to_mesh(mesh); bm.free()
        o = bpy.data.objects.new('soft', mesh); bpy.context.collection.objects.link(o)
        r = o.modifiers.new('r', 'REMESH'); r.mode, r.voxel_size = 'VOXEL', grain
        k = o.modifiers.new('k', 'SMOOTH'); k.factor, k.iterations = .5, 5
        deps = bpy.context.evaluated_depsgraph_get(); many = len(o.evaluated_get(deps).data.polygons) * 2
        d = o.modifiers.new('d', 'DECIMATE'); d.ratio = min(1, faces / many)
        deps = bpy.context.evaluated_depsgraph_get()
        bm = bmesh.new(); bm.from_mesh(bpy.data.meshes.new_from_object(o.evaluated_get(deps)))
        from mathutils import Euler
        backs = [(at, size, color, Euler(turn).to_matrix().inverted()) for at, size, color, turn in s.soft]
        def color(v):
            best, name_ = 9, 'white'
            for at, size, c, back in backs:
                q = back @ (v - at); d = Vector((q.x / size.x, q.y / size.y, q.z / size.z)).length
                if d < best - 1e-4: best, name_ = d, c
            if spots: name_ = spots(v, name_)
            return lin(C[name_])
        rows += corners(bm, color); bm.free()
    for verts, faces_, c, how in s.hard:
        bm = bmesh.new(); vs = [bm.verts.new(v) for v in verts]
        for f in faces_: bm.faces.new([vs[k] for k in f])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        if how is not True and how: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=how, segments=2, profile=.5, affect='EDGES', clamp_overlap=True)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        rows += corners(bm, lambda v: lin(C[c])); bm.free()
    # Blender's axes to the game's: ahead is -z there, and a file's ahead is the same
    seen, places, order = {}, [], []
    for v, n, c in rows:
        key = (round(v[0] * 2048), round(v[2] * 2048), round(-v[1] * 2048), round(n[0] * 64), round(n[2] * 64), round(-n[1] * 64), *(round(x * 255) for x in c))
        if key not in seen: seen[key] = len(places); places.append(key)
        order.append(seen[key])
    a = np.array(places, float); at, nor, col = (a[:, :3] / 2048).astype('<f4'), a[:, 3:6] / 64, (a[:, 6:9] / 255).astype('<f4')
    nor = (nor / np.maximum(np.linalg.norm(nor, axis=1, keepdims=True), 1e-6)).astype('<f4')
    parts = [at.tobytes(), nor.tobytes(), col.tobytes(), np.array(order, '<u2' if len(places) < 65536 else '<u4').tobytes()]
    views, data = [], b''
    for p in parts:
        views.append(dict(buffer=0, byteOffset=len(data), byteLength=len(p))); data += p + b'\0' * (-len(p) % 4)
    n = len(places); acc = lambda v, t, **k: dict(bufferView=v, componentType=5126, count=n, type=t, **k)
    j = dict(asset=dict(version='2.0', generator='autobouwe folk.py', extras=dict(slim=2)), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0, name=name)],
             meshes=[dict(primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, COLOR_0=2), indices=3, material=0)])],
             materials=[dict(pbrMetallicRoughness=dict(baseColorFactor=[1, 1, 1, 1], roughnessFactor=.72, metallicFactor=0))], buffers=[dict(byteLength=len(data))], bufferViews=views,
             accessors=[acc(0, 'VEC3', min=at.min(0).tolist(), max=at.max(0).tolist()), acc(1, 'VEC3'), acc(2, 'VEC3'), dict(bufferView=3, componentType=5123 if len(places) < 65536 else 5125, count=len(order), type='SCALAR')])
    t = json.dumps(j, separators=(',', ':')).encode(); t += b' ' * (-len(t) % 4)
    path = os.path.join(ASSETS, name + '.glb')
    open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(data)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(data), 0x004E4942) + data)
    print(f'{name}: {len(order) // 3} triangles, {os.path.getsize(path) // 1024} KB', flush=True)


# ---- people, 1.7 m. `plain` is what the game gives a colour.

def torso():        # origin at the hips
    s = Shape().ball((0, 0, .10), (.20, .16, .16), 'plain').ball((0, .035, .24), (.215, .20, .20), 'plain').ball((0, 0, .44), (.205, .145, .16), 'plain').ball((0, -.01, .55), (.09, .08, .08), 'plain')
    for k in range(3): s.egg((0, .232 - .02 * k, .20 + .12 * k), .013, 'yellow', 4)
    build('folk_torso', s, .025, 700)

def skirt():
    s = Shape().ball((0, 0, .44), (.19, .14, .16), 'plain').ball((0, .02, .28), (.20, .17, .18), 'plain').ball((0, -.01, .55), (.085, .075, .07), 'plain')
    s.turned([(.30, -.42), (.31, -.40), (.25, -.05), (.20, .16), (.17, .26)], 'plain', 22)
    s.turned([(.314, -.40), (.314, -.36), (.306, -.35)], 'white', 22)
    build('folk_skirt', s, .025, 600)

def arm():          # hangs from the shoulder
    s = Shape().limb((0, 0, 0), (.01, .02, -.27), .068, .056, 'plain').limb((.01, .02, -.27), (.01, .06, -.46), .056, .050, 'plain').ball((.01, .075, -.545), (.045, .055, .068), 'skin').ball((-.03, .10, -.52), (.02, .035, .022), 'skin')
    build('folk_arm', s, .018, 420)

def leg():
    s = Shape().limb((0, 0, 0), (0, .01, -.36), .095, .078, 'plain').limb((0, .01, -.36), (0, -.01, -.60), .078, .070, 'plain')
    s.limb((0, -.01, -.55), (0, -.01, -.76), .084, .072, 'boot').ball((0, .07, -.785), (.072, .145, .058), 'boot')
    build('folk_leg', s, .02, 460)

def head(name='folk_head', smile=1):       # origin at the neck
    s = Shape().ball((0, .01, .17), (.150, .155, .175), 'skin').ball((0, .03, .09), (.125, .125, .10), 'skin').ball((0, .175, .145), (.043, .055, .045), 'rosy').ball((0, 0, .0), (.065, .065, .06), 'skin')
    for k in (1, -1):
        s.ball((k * .155, -.005, .16), (.028, .040, .052), 'skin').ball((k * .085, .125, .105), (.045, .035, .035), 'rosy')
        s.egg((k * .058, .142, .215), (.036, .026, .044), 'white', 7).egg((k * .054, .165, .213), (.016, .010, .021), 'black', 6)
    s.egg((0, .143, .065), (.058, .018, .022), 'mouth', 6)
    build(name, s, .014, 1100)

def hats():
    s = Shape().turned([(.30, .235), (.31, .245), (.17, .262), (.155, .33), (.13, .385), (.05, .40)], 'straw', 24).turned([(.172, .262), (.172, .295), (.166, .296)], 'red', 24); build('folk_straw', s)
    s = Shape().turned([(.172, .215), (.178, .22), (.17, .30), (.13, .37), (.05, .395)], 'plain', 22).add([(x * .14, .13 + .14 * v * math.sqrt(1 - .75 * x * x), .238 - .02 * v) for v in (0, 1) for x in (-1, -.5, 0, .5, 1)], [(k, k + 1, k + 6, k + 5) for k in range(4)], 'plain'); build('folk_cap', s)
    s = Shape().turned([(.205, .21), (.21, .222), (.178, .235), (.175, .31), (.14, .38), (.05, .41)], 'yellow', 24).box((0, 0, .395), (.05, .30, .04), 'yellow'); build('folk_helmet', s)
    s = Shape().ball((0, -.045, .24), (.165, .145, .145), 'hair').ball((0, -.06, .41), (.085, .085, .075), 'hair').ball((.13, .02, .22), (.04, .08, .09), 'hair').ball((-.13, .02, .22), (.04, .08, .09), 'hair')
    for k in (1, -1):
        s.add([(k * .062 + math.cos(TAU * i / 14) * r, .172 + h, .212 + math.sin(TAU * i / 14) * r) for h in (0, .008) for r in (.050, .058) for i in range(14)], [(i + a, (i + 1) % 14 + a, (i + 1) % 14 + b, i + b) for a, b in ((0, 14), (14, 42), (42, 28), (28, 0)) for i in range(14)], 'black')
    build('folk_bun', s, .016, 700)
    s = Shape().ball((0, -.03, .255), (.162, .150, .130), 'plain').ball((.05, .07, .345), (.07, .07, .045), 'plain').ball((-.05, .06, .35), (.07, .07, .045), 'plain'); build('folk_hair', s, .016, 420)
    s = Shape().ball((.05, .19, .098), (.062, .026, .024), 'plain', (0, .35, 0)).ball((-.05, .19, .098), (.062, .026, .024), 'plain', (0, -.35, 0)); build('folk_moustache', s, .010, 220)

def umbrella():     # held at its grip, opens above
    s = Shape().rod((0, 0, -.10), (0, 0, .86), .010, 'steel', sides=8).rod((0, 0, -.16), (0, 0, -.04), .018, 'wood', sides=8)
    n = 16; rows = [(.02, .86), (.22, .82), (.42, .72), (.56, .58)]
    for k in range(8):
        v = [(r * (1 if i % 2 == 0 or r < .1 else .97) * math.cos(TAU * (k * 2 + i) / n), r * (1 if i % 2 == 0 or r < .1 else .97) * math.sin(TAU * (k * 2 + i) / n), z + d) for d in (0, -.012) for r, z in rows for i in (0, 1, 2)]
        f = [(j * 3 + i, j * 3 + i + 1, j * 3 + i + 4, j * 3 + i + 3) for j in range(3) for i in range(2)]
        f += [tuple(12 + q for q in reversed(t)) for t in f]
        s.hard.append((v, f, 'red' if k % 2 else 'white', 0))
    build('folk_umbrella', s)

def bag():
    s = Shape().box((0, 0, -.13), (.11, .24, .17), 'plain', .85, .025)
    s.add([(math.cos(a) * r * .001 + x, math.sin(a) * .085, -.05 + math.cos(a) * .085 * 1.2 + .02) for x, r in ((-.012, 1), (.012, 1)) for a in [TAU * k / 16 for k in range(16)]], [(k, (k + 1) % 16, 16 + (k + 1) % 16, 16 + k) for k in range(16)], 'brown')
    build('folk_bag', s)

def paper():
    s = Shape()
    for k in (1, -1):
        s.add([(0, .02, -.18), (k * .27, -.05, -.18), (k * .27, -.05, .18), (0, .02, .18), (0, .026, -.18), (k * .27, -.044, -.18), (k * .27, -.044, .18), (0, .026, .18)], [(0, 1, 2, 3), (7, 6, 5, 4)], 'white', 0)
        for r in range(7): s.box((k * .13, .001 - .0, .13 - r * .042), (.18, .042, .009 if r else .03), 'dark', bevel=0)
    build('folk_paper', s)

# ---- animals

def cow():
    patch = lambda v, c: 'black' if c == 'white' and noise.noise(Vector((v.x * 1.7 + 3.1, v.y * 1.9, v.z * 1.7))) > .02 else c
    s = Shape().ball((0, .55, 1.12), (.36, .46, .42), 'white').ball((0, 0, 1.05), (.43, .62, .44), 'white').ball((0, -.62, 1.13), (.37, .40, .40), 'white').limb((0, .85, 1.25), (0, 1.12, 1.42), .24, .19, 'white').ball((0, -.42, .66), (.18, .22, .16), 'pink')
    for x in (.07, -.07):
        for y in (-.34, -.50): s.ball((x, y, .50), (.027, .027, .06), 'pink')
    build('cow_body', s, .034, 1700, patch)
    s = Shape().ball((0, .06, .02), (.17, .20, .19), 'white').ball((0, .28, -.10), (.145, .20, .135), 'white').ball((0, .42, -.15), (.155, .11, .115), 'pink')
    for k in (1, -1):
        s.ball((k * .25, -.02, .08), (.13, .05, .065), 'black', (0, k * .3, 0)).limb((k * .10, .0, .18), (k * .17, .02, .32), .035, .014, 'horn')
        s.egg((k * .115, .195, .075), (.052, .045, .062), 'white', 8).egg((k * .122, .232, .075), (.026, .018, .036), 'black', 6).egg((k * .06, .525, -.13), (.020, .010, .026), 'mouth', 6)
    s.box((.25, -.05, -.005), (.012, .07, .08), 'yellow', bevel=.004)
    build('cow_head', s, .02, 1300, lambda v, c: 'black' if c == 'white' and abs(v.x) > .075 and v.y < .30 else c)
    s = Shape().limb((0, 0, 0), (0, .02, -.36), .125, .080, 'white').limb((0, .02, -.36), (0, 0, -.68), .078, .060, 'white').ball((0, .02, -.735), (.080, .092, .065), 'hoof'); build('cow_leg', s, .025, 380)
    s = Shape().limb((0, 0, 0), (0, -.10, -.55), .035, .022, 'white').ball((0, -.115, -.66), (.055, .055, .12), 'black'); build('cow_tail', s, .014, 260)

def sheep():
    s = Shape()
    for k in range(64):      # wool: lumps all over an egg
        z = 1 - 2 * (k + .5) / 64; a = k * 2.39996; r = math.sqrt(1 - z * z)
        s.ball((r * math.cos(a) * .26, r * math.sin(a) * .42, .62 + z * .25), .115, 'wool')
    s.ball((0, 0, .62), (.27, .43, .26), 'wool').ball((0, -.47, .66), (.07, .08, .08), 'wool'); build('sheep_body', s, .03, 1500)
    s = Shape().ball((0, .05, .02), (.10, .13, .12), 'dark').ball((0, .17, -.05), (.075, .10, .075), 'dark').ball((0, -.02, .12), (.115, .11, .08), 'wool').ball((.05, .04, .15), .06, 'wool').ball((-.05, .04, .15), .06, 'wool')
    for k in (1, -1): s.ball((k * .15, -.01, .04), (.085, .03, .042), 'dark', (0, k * .35, 0)).egg((k * .072, .125, .045), (.034, .028, .038), 'white', 7).egg((k * .078, .148, .045), (.017, .012, .022), 'black', 6)
    build('sheep_head', s, .014, 850)
    s = Shape().limb((0, 0, 0), (0, 0, -.38), .052, .034, 'dark').ball((0, .01, -.40), (.042, .05, .03), 'black'); build('sheep_leg', s, .014, 220)

def hen():
    s = Shape().ball((0, 0, .27), (.105, .15, .12), 'plain').limb((0, .10, .30), (0, .155, .45), .07, .048, 'plain').ball((0, .16, .475), .056, 'plain')
    for a in (-.35, 0, .35): s.limb((math.sin(a) * .03, -.12, .30), (math.sin(a) * .10, -.24, .44), .05, .03, 'plain')
    for y, z in ((.12, .535), (.155, .55), (.19, .54)): s.ball((0, y, z), (.014, .022, .028), 'red')
    s.ball((0, .205, .425), (.014, .016, .032), 'red').limb((0, .20, .475), (0, .255, .465), .020, .006, 'orange')
    for k in (1, -1): s.egg((k * .046, .183, .490), (.014, .014, .017), 'white', 6).egg((k * .054, .189, .490), (.008, .008, .010), 'black', 5)
    build('hen_body', s, .012, 1000)
    s = Shape().ball((.02, -.05, -.04), (.018, .11, .075), 'plain').ball((.02, -.13, -.05), (.014, .06, .035), 'plain'); build('hen_wing', s, .010, 200)
    s = Shape().rod((0, 0, 0), (0, 0, -.155), .010, 'orange', sides=6)
    for a in (-.5, 0, .5): s.rod((0, 0, -.153), (math.sin(a) * .05, math.cos(a) * .06, -.162), .009, 'orange', sides=6)
    build('hen_leg', s)

def duck():
    s = Shape().ball((0, 0, .17), (.10, .165, .095), 'plain').limb((0, .11, .20), (0, .14, .34), .052, .042, 'plain').ball((0, .155, .37), (.058, .066, .058), 'plain').limb((0, -.12, .20), (0, -.22, .27), .055, .018, 'plain')
    s.ball((0, .235, .355), (.034, .055, .014), 'orange')
    for k in (1, -1): s.egg((k * .046, .185, .392), (.013, .013, .017), 'white', 6).egg((k * .053, .191, .392), (.008, .008, .010), 'black', 5)
    build('duck_body', s, .013, 750)

def dog():
    s = Shape().ball((0, .20, .46), (.13, .17, .145), 'plain').ball((0, -.02, .45), (.115, .22, .12), 'plain').ball((0, -.22, .45), (.12, .13, .125), 'plain').limb((0, .30, .52), (0, .38, .62), .09, .075, 'plain').rod((0, .318, .60), (0, .345, .575), .095, 'red', sides=16); build('dog_body', s, .018, 800)
    s = Shape().ball((0, .03, .03), (.095, .105, .095), 'plain').ball((0, .15, -.01), (.055, .085, .05), 'white').ball((0, .225, .015), (.026, .022, .021), 'black').ball((0, .165, -.075), (.028, .06, .012), 'pink')
    for k in (1, -1): s.ball((k * .105, .0, .0), (.024, .055, .095), 'brown').egg((k * .045, .105, .065), (.024, .02, .028), 'white', 7).egg((k * .045, .121, .065), (.013, .009, .017), 'black', 6)
    build('dog_head', s, .013, 800)
    s = Shape().limb((0, 0, 0), (0, 0, -.30), .048, .032, 'plain').ball((0, .02, -.325), (.037, .055, .026), 'white'); build('dog_leg', s, .012, 180)
    s = Shape().limb((0, 0, 0), (0, -.17, .16), .030, .016, 'plain'); build('dog_tail', s, .010, 120)

# ---- things to knock over

def things():
    s = Shape().box((0, 0, .02), (.42, .42, .04), 'orange', bevel=.01).turned([(.15, .04), (.112, .26)], 'orange', 20).turned([(.114, .26), (.082, .42)], 'white', 20).turned([(.084, .42), (.055, .56)], 'orange', 20).turned([(.057, .56), (.03, .72), (.028, .72)], 'orange', 20); build('cone', s)
    s = Shape().box((0, 0, .56), (.50, .58, .88), 'plain', 1.12, .03).box((0, -.0, 1.03), (.62, .70, .07), 'plain', .94, .02).rod((-.24, -.30, .10), (.24, -.30, .10), .10, 'black', sides=16).rod((-.26, -.36, .98), (.26, -.36, .98), .02, 'black').box((0, .315, .62), (.20, .012, .14), 'white', bevel=.003); build('bin', s)
    s = Shape().ball((0, 0, .20), (.15, .13, .16), 'blue').ball((0, .02, .12), (.16, .15, .10), 'blue').ball((.07, .10, .035), (.055, .10, .035), 'boot').ball((-.07, .10, .035), (.055, .10, .035), 'boot').ball((.15, .05, .22), (.045, .05, .10), 'blue', (.3, .5, 0)).ball((-.15, .05, .22), (.045, .05, .10), 'blue', (.3, -.5, 0)).ball((.165, .09, .13), .036, 'skin').ball((-.165, .09, .13), .036, 'skin')
    s.turned([(.168, .125), (.172, .13), (.170, .155), (.165, .158)], 'black', 20).box((0, .165, .142), (.05, .02, .04), 'yellow', bevel=.004); build('gnome_body', s, .014, 700)
    s = Shape().ball((0, 0, .08), (.105, .10, .10), 'skin').ball((0, .06, .0), (.10, .065, .13), 'beard').ball((0, .115, .075), (.032, .034, .030), 'rosy')
    for k in (1, -1): s.egg((k * .042, .088, .118), (.022, .016, .026), 'white', 7).egg((k * .040, .102, .117), (.011, .007, .014), 'black', 6)
    s.turned([(.125, .135), (.13, .145), (.105, .21), (.065, .33), (.02, .46), (.002, .475)], 'red', 20); build('gnome_head', s, .012, 700)
    s = Shape().rod((0, 0, -.2), (0, 0, 1.45), .035, 'wood').rod((-.72, 0, 1.25), (.72, 0, 1.25), .028, 'wood').ball((0, 0, 1.08), (.20, .14, .26), 'red').limb((.1, 0, 1.25), (.52, 0, 1.24), .10, .07, 'red').limb((-.1, 0, 1.25), (-.52, 0, 1.24), .10, .07, 'red').ball((0, 0, 1.60), (.15, .15, .17), 'cream').ball((0, 0, .82), (.21, .15, .10), 'blue')
    for x in (.66, -.66):
        for a in range(6): s.rod((x * .85, 0, 1.24), (x * 1.12, math.cos(a) * .07, 1.24 + math.sin(a) * .07), .008, 'straw', sides=5)
    for k in (1, -1): s.egg((k * .055, .142, 1.64), .022, 'black', 6)
    s.limb((0, .14, 1.585), (0, .24, 1.575), .025, .006, 'orange').box((0, .142, 1.525), (.11, .012, .012), 'black', bevel=0)
    s.turned([(.27, 1.70), (.28, 1.71), (.16, 1.73), (.135, 1.90), (.03, 1.94)], 'brown', 20); build('scarecrow', s, .022, 1100)
    s = Shape().turned([(.17, 0), (.175, .02), (.175, .42), (.10, .54), (.095, .60), (.12, .62), (.12, .66), (.03, .68)], 'steel', 22).rod((.17, 0, .46), (.25, 0, .40), .015, 'steel').rod((-.17, 0, .46), (-.25, 0, .40), .015, 'steel'); build('churn', s)
    s = Shape()      # a piece of fence, 2.4 m, its origin in the middle on the ground
    for x in (-1.15, 0, 1.15): s.box((x, 0, .50), (.11, .11, 1.10), 'wood', .9, .012)
    for z in (.35, .66, .95): s.box((0, .065, z), (2.42, .035, .13), 'wood', bevel=.008)
    build('fence', s)
    s = Shape().turned([(.21, 0), (.215, .02), (.17, .055), (.15, .06), (.155, .075), (.105, .11), (.09, .112), (.092, .125), (.04, .16), (.005, .19)], 'dung', 18); build('pie', s)
    s = Shape().box((0, 0, .55), (.07, .07, 1.1), 'wood').box((0, .02, 1.18), (.26, .44, .24), 'red', .92, .05).box((0, .245, 1.20), (.17, .01, .04), 'white', bevel=.002).box((.145, .10, 1.27), (.012, .04, .16), 'yellow', bevel=.003); build('postbox', s)

def toilet():
    """A cabin on the building site: the box is one part and falls away, the seat stays. Its front is ahead."""
    s = Shape()
    for x in (-.53, .53): s.box((x, 0, 1.12), (.05, 1.06, 2.16), 'plain', bevel=.015)
    s.box((0, -.53, 1.12), (1.10, .05, 2.16), 'plain', bevel=.015).box((0, .53, 1.10), (1.0, .045, 2.06), 'plain', bevel=.015).box((0, 0, 2.26), (1.18, 1.18, .12), 'white', .86, .05)
    s.box((.0, .565, 1.12), (.80, .03, 1.86), 'white', bevel=.01).box((.33, .59, 1.10), (.05, .03, .14), 'steel', bevel=.008).rod((-.40, -.45, 2.2), (-.40, -.45, 2.62), .05, 'dark', sides=12)
    # a heart in the door
    v = [(.10 * 16 * math.sin(t) ** 3 / 16, .583, 1.68 + .10 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in [TAU * k / 28 for k in range(28)]]
    s.add(v, [tuple(range(28))], 'dark')
    build('toilet_box', s)
    s = Shape().box((0, 0, .04), (1.12, 1.12, .08), 'steel', bevel=.015).turned([(.17, .08), (.15, .16), (.23, .40), (.235, .44), (.22, .445)], 'white', 22, (0, -.12, 0)).box((0, -.36, .68), (.42, .16, .42), 'white', .95, .03).rod((.17, -.30, .80), (.17, -.25, .80), .02, 'steel')
    s.rod((.36, .1, .75), (.36, .22, .75), .055, 'white', sides=14); build('toilet_seat', s)

def cone_ice():     # what stands on the roof of the ice cream car
    s = Shape().turned([(.02, 0), (.20, .62), (.22, .63)], 'waffle', 20).ball((0, 0, .74), (.26, .26, .21), 'pink').ball((.02, 0, .98), (.21, .21, .18), 'white').ball((0, .0, 1.18), (.15, .15, .14), 'cream').ball((0, 0, 1.33), .055, 'red'); build('ice', s, .022, 900)

def town_car(name, long, wide, high, color, wheels, nose):
    """A van or a bus, its wheels the game's own. `nose` is how far the hood comes ahead of the windscreen."""
    s = Shape(); y1 = long / 2
    s.box((0, -nose / 2, .42 + (high - .42) / 2), (wide, long - nose, high - .42), color, .95, .07)
    if nose: s.box((0, y1 - nose / 2 - .05, .86), (wide * .97, nose + .3, .86), color, .93, .09)
    s.box((0, 0, .44), (wide * 1.01, long * .98, .16), 'dark', bevel=.03)
    s.box((0, y1 - nose + .005, high * .70), (wide * .84, .05, high * .27), 'boot', .97, .03)
    for k in (1, -1):
        s.box((k * wide * .36, y1 - .0, .72), (.24, .06, .15), 'cream', bevel=.02).box((k * wide * .40, -y1 + .0, .80), (.12, .05, .26), 'red', bevel=.015)
        for y in wheels: s.rod((k * (wide / 2 - .10), y, .36), (k * (wide / 2 + .012), y, .36), .47, 'dark', sides=20)
        s.box((k * (wide / 2 + .09), y1 - nose - .18, high * .66), (.12, .09, .24), 'dark', bevel=.02)
    return s

def cars():
    s = town_car('ice', 4.6, 1.9, 2.3, 'white', (1.45, -1.40), .75)
    s.box((0, -.4, .98), (1.925, 3.5, .20), 'pink', bevel=.02).box((0, -.4, .78), (1.925, 3.5, .10), 'sky', bevel=.02)
    for k in (1, -1): s.box((k * .915, -.65, 1.60), (.05, 1.9, .66), 'boot', bevel=.02)
    for i in range(8):       # the striped awning, on the pavement's side
        y = -1.66 + i * .28; top = [(.93, y, 2.06), (.93, y + .28, 2.06), (1.62, y + .28, 1.86), (1.62, y, 1.86), (1.62, y + .28, 1.76), (1.62, y, 1.76)]
        s.add(top + [(x - .01, y_, z - .015) for x, y_, z in top], [(0, 1, 2, 3), (3, 2, 4, 5), (9, 8, 7, 6), (11, 10, 8, 9)], 'pink' if i % 2 else 'white', 0)
    build('ice_car', s)
    s = town_car('bus', 9.6, 2.45, 3.0, 'yellow', (3.1, -2.7), 0)
    s.box((0, 0, 1.05), (2.475, 9.4, .12), 'white', bevel=.01)
    for k in (1, -1):
        for i in range(6): s.box((k * 1.185, -4.0 + i * 1.42, 2.02), (.06, 1.24, .84), 'boot', bevel=.03)
    s.box((0, 4.815, 2.72), (1.7, .04, .26), 'dark', bevel=.01).box((0, -4.8, 2.0), (1.9, .05, .8), 'boot', bevel=.03)
    build('bus', s)

def noses():        # what the monster truck wears in front; y is ahead, the origin at the middle of its grille
    s = Shape()     # a shark: a mouth full of teeth, and two mean eyes on the hood
    s.box((0, .10, -.06), (1.50, .10, .50), 'red', 1.0, .04)
    for k in range(9):
        x = -.64 + k * .16; b = .10 * (abs(x) / .64) ** 2
        s.rod((x, .17 - b, .20), (x, .22 - b, -.04), .078, 'white', .004, 4).rod((x + .08 if k < 8 else x, .17 - b, -.32), (x + .08 if k < 8 else x, .22 - b, -.10), .072, 'white', .004, 4)
    for k in (1, -1): s.ball((k * .40, -.35, .42), (.17, .13, .15), 'white').ball((k * .37, -.24, .44), (.07, .05, .08), 'boot').box((k * .40, -.30, .56), (.36, .24, .06), 'dark', bevel=.02)
    build('nose_shark', s, .01, 1500)
    s = Shape()     # a bull: horns, and a ring through its nose
    for k in (1, -1): s.limb((k * .42, -.10, .46), (k * .86, .06, .56), .125, .105, 'cream').limb((k * .86, .06, .56), (k * 1.08, .34, .84), .105, .055, 'cream').limb((k * 1.08, .34, .84), (k * 1.06, .52, 1.10), .055, .010, 'dark').ball((k * .42, -.10, .46), (.15, .15, .15), 'dark')
    ring = [(math.cos(t * math.tau / 14 ) * .17, .20 + .05 * math.sin(t), -.24 + math.sin(t * math.tau / 14) * .17) for t in range(15)]
    for a, b in zip(ring, ring[1:]): s.limb(a, b, .028, .028, 'yellow')
    build('nose_bull', s, .01, 1300)
    s = Shape()     # a clown: a red ball, a wig, and a smile
    s.ball((0, .30, .02), (.30, .28, .30), 'red')
    for k in (1, -1):
        s.ball((k * .40, -.35, .44), (.17, .13, .17), 'white').ball((k * .38, -.24, .44), (.07, .05, .09), 'sky')
        for j in range(4): s.ball((k * (.86 + .10 * (j % 2)), -.62 - .16 * j, .66 + .12 * j), (.21, .19, .20), 'pink' if j % 2 else 'yellow')
    for j in range(9): t = math.pi * (1.12 + .76 * j / 8); s.ball((math.cos(t) * .58, .14, .02 + math.sin(t) * .36), (.085, .06, .06), 'white')
    build('nose_clown', s, .01, 1600)

ALL = [noses, cars, torso, skirt, arm, leg, head, hats, umbrella, bag, paper, cow, sheep, hen, duck, dog, things, toilet, cone_ice]
if __name__ == '__main__':
    for f in ALL:
        if not sys.argv[1:] or f.__name__ in sys.argv[1:]: f()
