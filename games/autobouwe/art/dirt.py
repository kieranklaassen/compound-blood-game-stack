"""Mud for the vehicles: a skin just above what the wheels throw it on, cut into patches that the game washes off one by one.

    python art/dirt.py [tractor tipper ...]

It reads the models in assets/, writes assets/mud/NAME_N.glb and, for the game, where each patch is: game/dirt.blood.
A patch goes away by sinking into the machine along its own normal, so thin mud goes first and the thick clods last.
Coordinates are the models': x right, y ahead, z up."""
import bpy, bmesh, json, math, pathlib, random, struct, sys
import numpy as np
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'mud'
# name: files, wheels that throw (x, y, z, radius), so many metres a patch, how dirty
SETS = {
    'tractor': (['tractor_paint', 'tractor_frame', 'tractor_cab', 'tractor_glass'], [(1.0, 0, .97, .97), (.94, 2.78, .73, .73)], .85, 1.0),
    'loader': (['loader_paint', 'loader_iron', 'bucket'], [(.94, 2.78, .73, .73)], 1.0, .95),
    'spikes': (['loader_paint', 'loader_iron', 'spikes'], [(.94, 2.78, .73, .73)], 1.0, .85),
    'blade': (['blade_paint', 'blade_iron'], [(.94, 2.78, .73, .73)], 1.0, 1.0),
    'tipper': (['tipper_paint', 'tipper_iron'], [(.95, -4.1, .53, .53), (.95, -5.16, .53, .53)], 1.05, 1.0),
    'tank': (['tank_paint', 'tank_iron'], [(1.1, -4.45, .76, .76)], 1.05, 1.0),
    'plough': (['plough_paint', 'plough_iron'], [], 1.1, 1.25),
    'flat': (['flat_paint', 'flat_iron'], [(.95, -5.0, .53, .53), (.95, -6.06, .53, .53)], 1.2, .95),
}
MOST = 32      # patches a vehicle
GRAIN = .045   # metres: how fine the skin of mud is
LINEAR = lambda h: np.array([((h >> s & 255) / 255) ** 2.2 for s in (16, 8, 0)])
WETTEST, DRIEST = LINEAR(0x45321F), LINEAR(0x846747)


def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def cloud(p, scale, many=3):
    return noise.fractal(p * scale, .9, 2.1, many, noise_basis='PERLIN_ORIGINAL')


def welded(files):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for f in files:
        bpy.ops.import_scene.gltf(filepath=str(ROOT / 'assets' / f'{f}.glb'))
    bm = bmesh.new()
    for o in bpy.context.scene.objects:
        if o.type == 'MESH':
            m = o.data.copy()
            m.transform(o.matrix_world)
            bm.from_mesh(m)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0008)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    return bm


def dirt_at(p, n, wheels, much):
    """Above 0 there is mud, and so thick it is."""
    low = 1.0 - smooth(.35, 2.5, p.z)
    near = 0.0
    for x, y, z, r in wheels:
        d = math.hypot(p.y - y, p.z - z) - r
        near = max(near, (1 - smooth(.0, .75, d)) * (1 - smooth(.5, 1.3, abs(abs(p.x) - x))))
    cover = .10 + .66 * low + .30 * near - .16 * max(n.z, 0) * smooth(1.2, 2, p.z) + .10 * max(-n.y, 0)
    q = Vector((p.x, p.y, p.z * .72))
    rough = .5 + .42 * cloud(q + Vector((7, 3, 1)), 1.7) + .30 * cloud(q, 5.2) + .22 * cloud(q, 14)
    return cover * much - rough


def build(name):
    files, wheels, side, much = SETS[name]
    bm = welded(files)
    tree = BVHTree.FromBMesh(bm)
    for _ in range(7):
        long = [e for e in bm.edges if e.calc_length() > .062]
        if not long:
            break
        bmesh.ops.subdivide_edges(bm, edges=long, cuts=1, use_grid_fill=False)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    bm.normal_update()
    bm.verts.ensure_lookup_table()
    random.seed(4)
    ways = [Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))) for _ in range(6)]

    def seen(p, n):
        free = 0
        for w in ways:
            d = (n * 1.1 + w * .8).normalized()
            if tree.ray_cast(p + n * .012, d, 1.6)[0] is None:
                free += 1
        return free >= 2

    amount = [dirt_at(v.co, v.normal, wheels, much) for v in bm.verts]
    kept = [f for f in bm.faces if max(amount[v.index] for v in f.verts) > 0 and f.calc_area() > 2e-6 and seen(f.calc_center_median(), f.normal)]
    # patches: by the side that they look to, then by place
    cells = {}
    for f in kept:
        n, c = f.normal, f.calc_center_median()
        k = max(range(3), key=lambda i: abs(n[i]) * (1.15 if i == 0 else 1))
        s = 1 if n[k] > 0 else -1
        if k == 2 and s < 0:
            k, s = 0, (1 if c.x > 0 else -1)      # what looks down goes with the side it is on
        others = [i for i in range(3) if i != k]
        key = (k, s, *(math.floor(c[i] / side + (.5 if i == 0 else 0)) for i in others), 0 if k != 0 or abs(c.x) > .55 else 1)
        cells.setdefault(key, []).append(f)
    # too small ones join the nearest of their side
    middle = lambda fs: sum((f.calc_center_median() * f.calc_area() for f in fs), Vector()) / max(sum(f.calc_area() for f in fs), 1e-9)
    while True:
        areas = {k: sum(f.calc_area() for f in v) for k, v in cells.items()}
        small = min(areas, key=areas.get)
        same = [k for k in cells if k[:2] == small[:2] and k != small]
        if areas[small] > .10 and len(cells) <= MOST or not same:
            if areas[small] < .02:
                del cells[small]
                continue
            break
        at = middle(cells[small])
        near = min(same, key=lambda k: (middle(cells[k]) - at).length)
        cells[near] += cells.pop(small)
    patches, triangles = [], 0
    for n, (key, faces) in enumerate(sorted(cells.items())):
        index, verts, tris = {}, [], []
        ways_ = Vector((0, 0, 0))
        for f in faces:
            ways_ += f.normal * f.calc_area()
            for v in f.verts:
                if v.index not in index:
                    index[v.index] = len(verts)
                    a = amount[v.index]
                    lump = .5 + .5 * cloud(v.co, 26, 2)
                    # below 0 it dives under the paint, so its edge is round and not a row of triangles
                    up = max(-.012, a * .06) if a < 0 else .0018 + min(a, .55) * .045 * (.55 + .9 * lump)
                    thick = smooth(.02, .42, a + .16 * (lump - .5))
                    color = DRIEST * (1 - thick) + WETTEST * thick
                    color = color * (.82 + .36 * lump)
                    verts.append((v.co + v.normal * up, v.normal, np.clip(color, 0, 1)))
            tris.append([index[v.index] for v in f.verts])
        verts, tris = coarser(verts, tris)
        # drops that flew: small flat lumps between the big ones
        r = random.Random(n * 7 + len(name))
        for f in r.choices(faces, weights=[f.calc_area() for f in faces], k=int(15 * sum(f.calc_area() for f in faces) / .4)):
            a, b = r.random(), r.random()
            if a + b > 1: a, b = 1 - a, 1 - b
            v0, v1, v2 = (v.co for v in f.verts)
            c, nn = v0 + (v1 - v0) * a + (v2 - v0) * b, f.normal
            u = nn.orthogonal().normalized(); w = nn.cross(u)
            size = .006 + .022 * r.random() ** 3
            start = len(verts)
            dry = DRIEST * (.6 + .5 * r.random())
            verts.append((c + nn * (.003 + size * .22), nn, dry))
            for k in range(5):
                t = k * math.tau / 5; q = size * r.uniform(.7, 1.25)
                d = u * math.cos(t) + w * math.sin(t)
                verts.append((c + d * q - nn * .001, (nn + d).normalized(), dry))
            for k in range(5):
                tris.append([start, start + 1 + k, start + 1 + (k + 1) % 5])
        way = ways_.normalized() if ways_.length > 1e-6 else Vector((key[1], 0, 0))
        write(OUT / f'{name}_{n}.glb', verts, tris)
        at = middle(faces)
        patches.append(dict(at=(at.x, at.z, -at.y), way=(way.x, way.z, -way.y)))
        triangles += len(tris)
    print(name, len(patches), 'patches', triangles, 'triangles', flush=True)
    return patches


def coarser(verts, tris):
    """Corners that lie close together and look the same way become one."""
    home, sums, names = [], [], {}
    for p, n, c in verts:
        k = max(range(3), key=lambda i: abs(n[i]))
        key = (*(round(x / GRAIN) for x in p), k, n[k] > 0)
        if key not in names:
            names[key] = len(sums)
            sums.append([Vector((0, 0, 0)), Vector((0, 0, 0)), np.zeros(3), 0])
        s = sums[names[key]]
        s[0] += p; s[1] += n; s[2] += c; s[3] += 1
        home.append(names[key])
    out = [(s[0] / s[3], s[1].normalized() if s[1].length > 1e-6 else Vector((0, 0, 1)), s[2] / s[3]) for s in sums]
    left, had = [], set()
    for t in tris:
        a, b, c = (home[i] for i in t)
        if a == b or b == c or a == c or frozenset((a, b, c)) in had:
            continue
        had.add(frozenset((a, b, c)))
        left.append([a, b, c])
    return out, left


def write(path, verts, tris):
    """A small .glb without pictures: place, normal, colour."""
    P = np.array([(p.x, p.z, -p.y) for p, _, _ in verts], '<f4')
    N = np.array([(n.x, n.z, -n.y) for _, n, _ in verts], '<f4')
    C = (np.array([[*c, 1] for _, _, c in verts]) * 65535 + .5).astype('<u2')
    I = np.array(tris, '<u4').ravel()
    small = len(verts) < 65536
    I = I.astype('<u2') if small else I
    parts = [P.tobytes(), N.tobytes(), C.tobytes(), I.tobytes()]
    at, views, data = 0, [], b''
    for k, b in enumerate(parts):
        views.append(dict(buffer=0, byteOffset=len(data), byteLength=len(b), target=34963 if k == 3 else 34962))
        data += b + b'\0' * (-len(b) % 4)
    acc = [dict(bufferView=0, componentType=5126, count=len(P), type='VEC3', min=P.min(0).tolist(), max=P.max(0).tolist()),
           dict(bufferView=1, componentType=5126, count=len(P), type='VEC3'),
           dict(bufferView=2, componentType=5123, normalized=True, count=len(P), type='VEC4'),
           dict(bufferView=3, componentType=5123 if small else 5125, count=len(I), type='SCALAR')]
    j = dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0)],
             meshes=[dict(primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, COLOR_0=2), indices=3, material=0)])],
             materials=[dict(name='mud', pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=.82))],
             accessors=acc, bufferViews=views, buffers=[dict(byteLength=len(data))])
    t = json.dumps(j, separators=(',', ':')).encode()
    t += b' ' * (-len(t) % 4)
    path.write_bytes(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(data)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(data), 0x004E4942) + data)


def tyre():
    """Mud in a tyre of radius 1 and width 1, between its lugs and on its sides. It sinks when it is made smaller."""
    prof = [(.47, .62), (.50, .72), (.505, .82), (.485, .90), (.44, .945), (.30, .965), (.10, .97), (-.10, .97), (-.30, .965), (-.44, .945), (-.485, .90), (-.505, .82), (-.50, .72), (-.47, .62)]
    fine = []
    for a, b in zip(prof, prof[1:]):
        fine += [(a[0] + (b[0] - a[0]) * k / 3, a[1] + (b[1] - a[1]) * k / 3) for k in range(3)]
    fine.append(prof[-1])
    sides, rows = 120, len(fine)
    verts, tris = [], []
    for i, (x, r) in enumerate(fine):
        a, b = fine[max(i - 1, 0)], fine[min(i + 1, rows - 1)]
        out = Vector((-(b[1] - a[1]), b[0] - a[0])).normalized() * -1      # across, outwards
        for k in range(sides):
            t = k * math.tau / sides
            p = Vector((x, math.cos(t) * r, math.sin(t) * r))
            tread = smooth(.86, .95, r)
            h = (.62 + .30 * tread) - (.5 + .55 * cloud(p, 4.2) + .35 * cloud(p, 12))
            lump = .5 + .5 * cloud(p, 21, 2)
            up = max(h, -.35) * .06 + .012 * lump * tread
            thick = smooth(.0, .5, h)
            n = Vector((out[0], math.cos(t) * out[1], math.sin(t) * out[1]))
            verts.append((p + n * up, n, np.clip((DRIEST * (1 - thick) + WETTEST * thick) * (.8 + .4 * lump), 0, 1)))
    for i in range(rows - 1):
        for k in range(sides):
            a, b, c, d = i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + k, (i + 1) * sides + (k + 1) % sides
            tris += [[a, b, c], [b, d, c]]
    p0, p1, p2 = (verts[i][0] for i in tris[0])
    if (p1 - p0).cross(p2 - p0).dot(verts[tris[0][0]][1]) < 0:
        tris = [[a, c, b] for a, b, c in tris]
    write(OUT / 'tyre.glb', verts, tris)


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    kept = ROOT / 'art' / 'dirt.json'
    if sys.argv[1:2] == ['--one']:           # one vehicle, for the run below
        print('PATCHES ' + json.dumps(build(sys.argv[2])))
        sys.exit()
    known = json.loads(kept.read_text()) if kept.exists() else {}
    import concurrent.futures, subprocess
    def alone(name):
        for old in OUT.glob(f'{name}_*.glb'):
            old.unlink()
        out = subprocess.run([sys.executable, __file__, '--one', name], capture_output=True, text=True, check=True).stdout.splitlines()
        print(next(l for l in out if l.startswith(name + ' ')), flush=True)
        return json.loads(next(l for l in out if l.startswith('PATCHES '))[8:])
    names = sys.argv[1:] or list(SETS)
    with concurrent.futures.ThreadPoolExecutor(4) as crew:
        known.update(zip(names, crew.map(alone, names)))
    tyre()
    kept.write_text(json.dumps(known))
    lines, first = [], 0
    names = [n for n in SETS if n in known]
    for n in names:
        for p in known[n]:
            lines.append('    Patch { at: kit.Vec3 { x: %.3f, y: %.3f, z: %.3f }, way: kit.Vec3 { x: %.3f, y: %.3f, z: %.3f } },' % (*p['at'], *p['way']))
    spans, first = [], 0
    for n in names:
        spans.append(f'/// {n}: the first patch, and how many.\npub const {n.upper()}_MUD: (u64, u64) = ({first}, {len(known[n])})')
        first += len(known[n])
    total = first
    files = ', '.join(f'"mud/{n}_{k}.glb"' for n in names for k in range(len(known[n])))
    (ROOT / 'game' / 'dirt.blood').write_text(f'''/// Where each patch of mud is. Made by art/dirt.py: change it there.
namespace game

/// The middle of a patch, and the way it looks: washed, it sinks the other way.
@derive(Copy)
pub struct Patch {{ pub at: kit.Vec3, pub way: kit.Vec3 }}

{chr(10).join(spans)}
pub const PATCHES: u64 = {total}

pub const PATCH: [Patch; {total}] = [
{chr(10).join(lines)}
]
fn mud_files() -> Vec<str> {{ [{files}] }}
''')
