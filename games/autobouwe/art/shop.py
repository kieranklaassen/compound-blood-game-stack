"""Tools for machines of sheet metal, cast iron and rubber, made in Blender (bpy). Metres: x right, y ahead, z up."""
import math
import os
import bpy
import bmesh
from mathutils import Vector, Matrix

TAU = math.tau
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')

# name: colour (as seen, 0 to 1), roughness, metal, how much it is weathered
STUFF = {
    'paint': ((0.94, 0.94, 0.94), 0.30, 0.0, 0.5),
    'black': ((0.055, 0.058, 0.062), 0.55, 0.0, 0.6),
    'cast': ((0.17, 0.175, 0.185), 0.62, 0.25, 1.0),
    'steel': ((0.62, 0.62, 0.63), 0.32, 1.0, 0.6),
    'worn': ((0.36, 0.35, 0.34), 0.5, 1.0, 1.0),
    'chrome': ((0.82, 0.82, 0.83), 0.14, 1.0, 0.2),
    'rubber': ((0.075, 0.074, 0.073), 0.88, 0.0, 1.0),
    'seat': ((0.10, 0.10, 0.11), 0.8, 0.0, 0.4),
    'red': ((0.75, 0.05, 0.04), 0.25, 0.0, 0.2),
    'amber': ((0.95, 0.42, 0.04), 0.22, 0.0, 0.2),
    'lens': ((0.93, 0.95, 0.97), 0.10, 0.0, 0.1),
    'window': ((0.035, 0.05, 0.06), 0.05, 0.0, 0.05),
    'glass': ((0.6, 0.7, 0.7), 0.05, 0.0, 0.0),
    'skinny': ((0.86, 0.84, 0.78), 0.5, 0.0, 0.3),
    'pink': ((0.92, 0.30, 0.48), 0.6, 0.0, 0.2),
    'sand': ((0.70, 0.56, 0.36), 0.95, 0.0, 1.0),
    'rock': ((0.46, 0.44, 0.42), 0.9, 0.0, 1.0),
    'blue': ((0.05, 0.22, 0.62), 0.6, 0.0, 0.2),
    'white': ((0.93, 0.93, 0.92), 0.35, 0.0, 0.3),
    'orange': ((0.88, 0.30, 0.05), 0.4, 0.0, 0.6),
    'plank': ((0.42, 0.31, 0.20), 0.85, 0.0, 1.0),
    'straw': ((0.74, 0.60, 0.32), 0.92, 0.0, 1.0),
    'grain': ((0.80, 0.60, 0.26), 0.95, 0.0, 1.0),
    'yellow': ((0.93, 0.68, 0.08), 0.45, 0.0, 0.9),
    'siren': ((0.03, 0.16, 0.90), 0.15, 0.0, 0.1),
    'hose': ((0.86, 0.80, 0.66), 0.8, 0.0, 0.7),
}
LIT = {'siren': 0.5, 'red': 0.35, 'amber': 0.35, 'lens': 0.55}


def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for name in STUFF:
        bpy.data.materials.new(name)


def put(name, verts, faces, stuff, bevel=0.0, segments=2, smooth=True, angle=35):
    """A mesh out of places and faces, with broken edges."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([tuple(v) for v in verts], [], faces)
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel:
        sharp = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(angle)]
        bmesh.ops.bevel(bm, geom=sharp, offset=bevel, segments=segments, profile=0.5, affect='EDGES', clamp_overlap=True)
    bm.to_mesh(mesh)
    bm.free()
    thing = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(thing)
    mesh.materials.append(bpy.data.materials[stuff])
    if smooth:
        for p in mesh.polygons:
            p.use_smooth = True
        thing.data.set_sharp_from_angle(angle=math.radians(angle + 5))
    return thing


def turned(thing, about, angle, at=(0, 0, 0)):
    at = Vector(at)
    thing.data.transform(Matrix.Translation(at) @ Matrix.Rotation(angle, 4, about) @ Matrix.Translation(-at))
    return thing


def moved(thing, by):
    thing.data.transform(Matrix.Translation(Vector(by)))
    return thing


def mirrored(thing):
    """The same on the other side of the machine."""
    twin = thing.copy()
    twin.data = thing.data.copy()
    bpy.context.collection.objects.link(twin)
    twin.data.transform(Matrix.Scale(-1, 4, (1, 0, 0)))
    twin.data.flip_normals()
    return twin


def both(thing):
    mirrored(thing)
    return thing


def box(at, size, stuff, bevel=0.012, segments=2, taper=(1, 1), shift=(0, 0)):
    """`taper` is the top's size against the bottom's, `shift` moves the top."""
    (x, y, z), (w, d, h) = at, (s / 2 for s in size)
    out = []
    for side, up in ((-1, 0), (1, 1)):
        tx, ty = (taper if up else (1, 1))
        sx, sy = (shift if up else (0, 0))
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            out.append((x + a * w * tx + sx, y + b * d * ty + sy, z + side * h))
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return put('box', out, faces, stuff, min(bevel, w * .8, d * .8, h * .8), segments)


def rod(a, b, radius, stuff, sides=14, bevel=0.0, end=None):
    """A round bar from a to b; `end` is its radius there."""
    a, b = Vector(a), Vector(b)
    way = (b - a).normalized()
    side = way.orthogonal().normalized()
    up = way.cross(side)
    verts, end = [], radius if end is None else end
    for at, r in ((a, radius), (b, end)):
        for k in range(sides):
            t = TAU * k / sides
            verts.append(at + side * math.cos(t) * r + up * math.sin(t) * r)
    faces = [(k, (k + 1) % sides, sides + (k + 1) % sides, sides + k) for k in range(sides)]
    faces += [tuple(reversed(range(sides))), tuple(range(sides, 2 * sides))]
    return put('rod', verts, faces, stuff, bevel, 2)


def pipe(path, radius, stuff, sides=10, soft=3):
    """A tube along a way, its bends rounded."""
    pts = [Vector(p) for p in path]
    for _ in range(soft):
        next_ = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            next_ += [a.lerp(b, .25), a.lerp(b, .75)]
        pts = next_ + [pts[-1]]
    verts, faces = [], []
    side = (pts[1] - pts[0]).orthogonal().normalized()
    for i, p in enumerate(pts):
        way = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        side = (side - way * side.dot(way)).normalized()
        up = way.cross(side)
        verts += [p + side * math.cos(TAU * k / sides) * radius + up * math.sin(TAU * k / sides) * radius for k in range(sides)]
    for i in range(len(pts) - 1):
        faces += [(i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k) for k in range(sides)]
    faces += [tuple(reversed(range(sides))), tuple(range(len(verts) - sides, len(verts)))]
    return put('pipe', verts, faces, stuff)


def plate(outline, x0, x1, stuff, bevel=0.008, segments=2):
    """A flat outline in (y, z), as thick as from x0 to x1."""
    n = len(outline)
    verts = [(x0, y, z) for y, z in outline] + [(x1, y, z) for y, z in outline]
    faces = [tuple(range(n)), tuple(reversed(range(n, 2 * n)))]
    faces += [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)]
    return put('plate', verts, faces, stuff, bevel, segments)


def skin(rows, stuff, thick=0.0, closed=False, angle=35, caps=False):
    """A sheet over rows of places, each row as many."""
    n = len(rows[0])
    verts = [v for row in rows for v in row]
    faces = []
    for i in range(len(rows) - 1):
        for k in range(n if closed else n - 1):
            m = (k + 1) % n
            faces.append((i * n + k, i * n + m, (i + 1) * n + m, (i + 1) * n + k))
    if caps:
        faces += [tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))]
    thing = put('skin', verts, faces, stuff, angle=angle)
    if thick:
        mod = thing.modifiers.new('thick', 'SOLIDIFY')
        mod.thickness, mod.offset = thick, 0
        edge = thing.modifiers.new('edge', 'BEVEL')
        edge.width, edge.segments, edge.limit_method, edge.angle_limit = thick * .3, 1, 'ANGLE', math.radians(50)
    return thing


def lathe(profile, stuff, sides=48, angle=35):
    """A profile of (x, radius) turned about the x axis."""
    rows = [[(x, r * math.cos(TAU * k / sides), r * math.sin(TAU * k / sides)) for k in range(sides)] for x, r in profile]
    return skin(rows, stuff, closed=True, angle=angle)


def bolts(x, ring, many, size, stuff='steel', way=1, start=0.0):
    for k in range(many):
        t = TAU * k / many + start
        c = Vector((x, ring * math.cos(t), ring * math.sin(t)))
        rod(c, c + Vector((way * size * .8, 0, 0)), size, stuff, 6, 0.002)


def letters(text, at, high, stuff, facing, thick=.006):
    """Raised letters. `facing` is the side they are read from: 'right', 'left', 'ahead' or 'behind'."""
    curve = bpy.data.curves.new(text, 'FONT')
    curve.body, curve.align_x, curve.align_y = text, 'CENTER', 'CENTER'
    curve.size, curve.extrude, curve.offset, curve.space_character = high * 1.42, thick, high * .035, 1.12
    curve.resolution_u = 3
    thing = bpy.data.objects.new(text, curve)
    bpy.context.collection.objects.link(thing)
    bpy.context.view_layer.update()
    mesh = bpy.data.meshes.new_from_object(thing.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(thing)
    out = bpy.data.objects.new(text, mesh)
    bpy.context.collection.objects.link(out)
    mesh.materials.clear()
    mesh.materials.append(bpy.data.materials[stuff])
    spin = {'behind': 0, 'right': math.pi / 2, 'ahead': math.pi, 'left': -math.pi / 2}[facing]
    mesh.transform(Matrix.Translation(Vector(at)) @ Matrix.Rotation(spin, 4, 'Z') @ Matrix.Rotation(math.pi / 2, 4, 'X'))
    return out


def shader(mat, relief):
    """What a surface looks like: its own colour, dirt in the corners, large pale and dark patches, dust from below."""
    colour, rough, metal, old = STUFF[mat.name]
    mat.use_nodes = True
    t = mat.node_tree
    t.nodes.clear()
    new, link = t.nodes.new, t.links.new

    def maths(op, a, b, clamp=True):
        n = new('ShaderNodeMath')
        n.operation, n.use_clamp = op, clamp
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                link(v, n.inputs[i])
        return n.outputs[0]

    def noise(scale, detail=5):
        n = new('ShaderNodeTexNoise')
        n.inputs['Scale'].default_value, n.inputs['Detail'].default_value = scale, detail
        link(geo.outputs['Object'], n.inputs['Vector'])
        return n.outputs['Fac'] if 'Fac' in n.outputs else n.outputs[0]

    def mix(fac, a, b):
        n = new('ShaderNodeMix')
        n.data_type = 'RGBA'
        for socket, v in ((n.inputs[0], fac), (n.inputs[6], a), (n.inputs[7], b)):
            if isinstance(v, (int, float)):
                socket.default_value = v
            elif isinstance(v, tuple):
                socket.default_value = (*v, 1)
            else:
                link(v, socket)
        return n.outputs[2]

    geo = new('ShaderNodeTexCoord')
    ao = new('ShaderNodeAmbientOcclusion')
    ao.samples = 12
    ao.inputs['Distance'].default_value = 0.22
    closed = maths('SUBTRACT', 1.0, ao.outputs['AO'])
    linear = tuple(c ** 2.2 for c in colour)
    patches = maths('MULTIPLY', maths('SUBTRACT', noise(2.6), 0.42), 1.4 * old)
    fine = noise(38, 8)
    base = mix(patches, linear, tuple(c * .74 for c in linear))
    grime = maths('MULTIPLY', maths('ADD', maths('MULTIPLY', closed, 1.25), maths('MULTIPLY', maths('SUBTRACT', fine, .5, False), .5, False)), .55 + .35 * old)
    base = mix(grime, base, (0.045, 0.036, 0.026) if mat.name != 'rubber' else (0.05, 0.042, 0.034))
    if mat.name in ('straw', 'grain'):       # stalks and grains: many small dark gaps
        stalks = new('ShaderNodeTexNoise')
        stalks.inputs['Scale'].default_value, stalks.inputs['Detail'].default_value = (55, 3)
        stretch = new('ShaderNodeMapping')
        stretch.inputs['Scale'].default_value = (.12, 1, 1) if mat.name == 'straw' else (1, 1, 1)
        link(geo.outputs['Object'], stretch.inputs['Vector'])
        link(stretch.outputs[0], stalks.inputs['Vector'])
        base = mix(maths('MULTIPLY', maths('SUBTRACT', stalks.outputs[0], .40), 3.2), tuple(c * .30 for c in linear), base)
    shine = maths('ADD', rough, maths('MULTIPLY', maths('ADD', grime, maths('MULTIPLY', maths('SUBTRACT', fine, .5, False), .6 * old, False), False), .5, False))
    out = new('ShaderNodeOutputMaterial')
    glow = new('ShaderNodeEmission')
    link(glow.outputs[0], out.inputs[0])
    packed = new('ShaderNodeCombineColor')
    link(maths('ADD', maths('MULTIPLY', ao.outputs['AO'], .9), .1), packed.inputs[0])
    link(shine, packed.inputs[1])
    packed.inputs[2].default_value = metal
    light = tuple(c * LIT.get(mat.name, 0) for c in linear)
    rgb = new('ShaderNodeRGB')
    rgb.outputs[0].default_value = (*light, 1)
    return {'colour': (glow, base), 'packed': (glow, packed.outputs[0]), 'light': (glow, rgb.outputs[0]), 'tree': t}


def save(name, size=1024, light=False, plain=None):
    """All that lies in the scene becomes assets/NAME.glb: one mesh, one material, its pictures baked."""
    bpy.context.view_layer.update()
    things = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    deps = bpy.context.evaluated_depsgraph_get()
    joined = bmesh.new()
    names = list(STUFF)
    for o in things:
        seen = o.evaluated_get(deps)
        mesh = bpy.data.meshes.new_from_object(seen, preserve_all_data_layers=True, depsgraph=deps)
        spot = names.index(o.data.materials[0].name)
        for p in mesh.polygons:
            p.material_index = spot
        joined.from_mesh(mesh)
        bpy.data.meshes.remove(mesh)
    for o in things:
        bpy.data.objects.remove(o)
    bmesh.ops.triangulate(joined, faces=joined.faces)
    mesh = bpy.data.meshes.new(name)
    joined.to_mesh(mesh)
    joined.free()
    whole = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(whole)
    for n in names:
        mesh.materials.append(bpy.data.materials[n])
    used = {p.material_index for p in mesh.polygons}
    bpy.context.view_layer.objects.active = whole
    whole.select_set(True)
    count = len(mesh.polygons)
    if plain:                      # glass: one colour, no pictures
        glass = bpy.data.materials.new('glass')
        glass.use_nodes = True
        b = glass.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*plain[:3], 1)
        b.inputs['Alpha'].default_value, b.inputs['Roughness'].default_value = plain[3], 0.05
        glass.surface_render_method = 'BLENDED'
        mesh.materials.clear()
        mesh.materials.append(glass)
        for p in mesh.polygons:
            p.material_index = 0
    else:
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=0.0025, area_weight=0.2)
        bpy.ops.object.mode_set(mode='OBJECT')
        scene = bpy.context.scene
        scene.render.engine = 'CYCLES'
        scene.cycles.samples = 4
        scene.cycles.device = 'CPU'
        scene.render.bake.margin = 4
        scene.view_settings.view_transform = 'Standard'
        made = {names[i]: shader(bpy.data.materials[names[i]], 0) for i in used}
        pictures = {}
        for kind in ('colour', 'packed') + (('light',) if light else ()):
            image = bpy.data.images.new(f'{name}_{kind}', size, size, alpha=False)
            image.colorspace_settings.name = 'Non-Color' if kind == 'packed' else 'sRGB'
            pictures[kind] = image
            for m in made.values():
                glow, source = m[kind]
                m['tree'].links.new(source, glow.inputs[0])
                node = m['tree'].nodes.new('ShaderNodeTexImage')
                node.image = image
                m['tree'].nodes.active = node
            bpy.ops.object.bake(type='EMIT')
        done = bpy.data.materials.new(name + '_metal')
        done.use_nodes = True
        t = done.node_tree
        b = t.nodes['Principled BSDF']
        def picture(kind):
            n = t.nodes.new('ShaderNodeTexImage')
            n.image = pictures[kind]
            pictures[kind].file_format = 'JPEG'
            pictures[kind].pack()
            return n
        t.links.new(picture('colour').outputs[0], b.inputs['Base Color'])
        parts = t.nodes.new('ShaderNodeSeparateColor')
        t.links.new(picture('packed').outputs[0], parts.inputs[0])
        t.links.new(parts.outputs[1], b.inputs['Roughness'])
        t.links.new(parts.outputs[2], b.inputs['Metallic'])
        if light:
            t.links.new(picture('light').outputs[0], b.inputs['Emission Color'])
            b.inputs['Emission Strength'].default_value = 1.0
        mesh.materials.clear()
        mesh.materials.append(done)
        for p in mesh.polygons:
            p.material_index = 0
    path = os.path.join(ASSETS, name + '.glb')
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_yup=True, export_apply=True,
                              export_image_format='JPEG', export_jpeg_quality=86, export_animations=False, export_skins=False,
                              export_morph=False, export_cameras=False, export_lights=False, export_extras=False)
    print(f'{name}: {count} triangles, {os.path.getsize(path) // 1024} KB', flush=True)


def pair(name, build, size=1024, light=False):
    """Two files of one thing: what the game tints (`paint`), and the rest."""
    for painted in (True, False):
        fresh()
        build()
        for o in list(bpy.context.scene.objects):
            if (o.data.materials[0].name == 'paint') != painted:
                bpy.data.objects.remove(o)
        save(name + ('_paint' if painted else '_iron'), size // 2 if painted else size, light and not painted)


def trio(name, build, size=1024, light=True, paint=512):
    """Up to three files of one thing: what the game tints (`_paint`), its glass (`_glass`), and the rest (`_iron`)."""
    for part in ('paint', 'iron', 'glass'):
        fresh()
        build()
        kind = lambda o: {'paint': 'paint', 'glass': 'glass'}.get(o.data.materials[0].name, 'iron')
        left = 0
        for o in list(bpy.context.scene.objects):
            if kind(o) != part:
                bpy.data.objects.remove(o)
            else:
                left += 1
        if left:
            save(f'{name}_{part}', paint if part == 'paint' else size, light and part == 'iron', (.55, .68, .70, .17) if part == 'glass' else None)


def pane(a, b, c, d, middle):
    """A sheet of glass between four corners, that looks away from `middle`."""
    a, b, c, d = (Vector(p) for p in (a, b, c, d))
    mesh = bpy.data.meshes.new('pane')
    order = [a, b, c, d]
    if (b - a).cross(c - a).dot((a + c) / 2 - Vector(middle)) < 0:
        order.reverse()
    mesh.from_pydata([tuple(v) for v in order], [], [(0, 1, 2, 3)])
    mesh.materials.append(bpy.data.materials['glass'])
    thing = bpy.data.objects.new('pane', mesh)
    bpy.context.collection.objects.link(thing)
    return thing


def cabin(low, high, z0, z1, mid=None, x=0.0, roof='paint', over=.07, post=.032):
    """A cab to look into. `low` and `high` are (half width, back, front) at its floor and its roof."""
    (w0, b0, f0), (w1, b1, f1) = low, high
    feet = [(-w0, b0), (w0, b0), (w0, f0), (-w0, f0)]
    tops = [(-w1, b1), (w1, b1), (w1, f1), (-w1, f1)]
    if mid is not None:                      # a post in the side, where the door closes
        k = (mid - b0) / (f0 - b0)
        m1 = b1 + (f1 - b1) * k
        feet.insert(2, (w0, mid)); tops.insert(2, (w1, m1))
        feet.append((-w0, mid)); tops.append((-w1, m1))
    n = len(feet)
    middle = (x, (b0 + f0) / 2, (z0 + z1) / 2)
    P = [(x + p[0], p[1], z0) for p in feet]
    Q = [(x + p[0], p[1], z1) for p in tops]
    for k in range(n):
        m = (k + 1) % n
        rod(P[k], Q[k], post, 'black', 8)
        rod(P[k], P[m], post, 'black', 8)
        rod(Q[k], Q[m], post, 'black', 8)
        pane(P[k], P[m], Q[m], Q[k], middle)
    box((x, (b0 + f0) / 2, z0 - .03), (w0 * 2 + .04, f0 - b0 + .04, .08), 'black', .02)
    box((x, (b1 + f1) / 2 + .03, z1 + .06), (w1 * 2 + over * 2, f1 - b1 + over * 2 + .06, .13), roof, .05, 4, (.93, .93))
    y = b0 + (f0 - b0) * .36
    box((x, y, z0 + .20), (.36, .38, .34), 'black', .05, 3, (.85, .85))
    box((x, y, z0 + .42), (.50, .48, .13), 'seat', .05, 4)
    turned(box((x, y - .24, z0 + .75), (.48, .13, .58), 'seat', .05, 4), 'X', .12, (x, y - .24, z0 + .45))
    front = f0 - .14
    rod((x, front, z0), (x, front - .22, z0 + .66), .04, 'black', 12, .006)
    ring = [(x + math.sin(TAU * k / 20) * .19, front - .22 - math.cos(TAU * k / 20) * .08, z0 + .67 + math.cos(TAU * k / 20) * .16) for k in range(21)]
    pipe(ring, .014, 'black', 6, 1)
    box((x + .3, front - .02, z0 + .62), (.03, .2, .2), 'black', .01)
    box((x + .34, y + .02, z0 + .40), (.16, .5, .3), 'black', .04, 3)


def lamp(at, size, stuff='lens', way=1):
    """A lamp in its black case; `way` is 1 ahead and -1 behind."""
    x, y, z = at
    w, h = size
    box((x, y, z), (w + .03, .07, h + .03), 'black', .014)
    box((x, y + way * .034, z), (w, .02, h), stuff, .008)


def beacon(x, y, z):
    rod((x, y, z), (x, y, z + .05), .062, 'black', 18, .008)
    rod((x, y, z + .05), (x, y, z + .17), .056, 'amber', 20, .018, .047)


def heap(x0, x1, y0, y1, z, high, stuff, rough=.03, n=16):
    """Something loose, heaped between those sides."""
    rows = []
    for i in range(n + 1):
        v = i / n
        row = []
        for k in range(n + 1):
            u = k / n
            hump = (math.sin(math.pi * u) * math.sin(math.pi * v)) ** .7
            row.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * v, z + high * hump + rough * (math.sin(u * 19 + v * 31) + .7 * math.sin(v * 53 - u * 23)) * hump))
        rows.append(row)
    return skin(rows, stuff, angle=80)
