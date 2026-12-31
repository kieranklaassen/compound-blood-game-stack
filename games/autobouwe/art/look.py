"""Puts the parts together in Blender and takes pictures: python art/look.py OUT.png [tyre]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop import *
out, tyre = sys.argv[1], (sys.argv[2:] or ['tyre_field'])[0]
bpy.ops.wm.read_factory_settings(use_empty=True)
def load(name, at=(0, 0, 0), size=(1, 1, 1), flip=False, tint=None):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(ASSETS, name + '.glb'))
    for o in set(bpy.data.objects) - before:
        if o.type != 'MESH': continue
        o.rotation_mode = 'XYZ'; o.data.transform(o.matrix_world); o.matrix_world = Matrix()
        o.data.transform(Matrix.Translation(at) @ (Matrix.Rotation(math.pi, 4, 'Z') if flip else Matrix()) @ Matrix.Diagonal((*size, 1)))
        if tint:
            m = o.data.materials[0]; t = m.node_tree; b = t.nodes['Principled BSDF']; src = b.inputs['Base Color'].links[0].from_socket
            n = t.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = 'MULTIPLY'; n.inputs[0].default_value = 1; n.inputs[7].default_value = (*tint, 1)
            t.links.new(src, n.inputs[6]); t.links.new(n.outputs[2], b.inputs['Base Color'])
RED = (.62, .035, .02)
load('tractor_paint', tint=RED)
for p in ('tractor_frame', 'tractor_cab', 'tractor_glass'): load(p)
for s in (1, -1):
    for y, r, w, x in ((0, .97, .62, 1.02), (2.78, .73, .50, .94)):
        load(tyre, (s * x, y, r), (w, r, r), s < 0); load('rim', (s * x, y, r), (w, r * 1.02, r * 1.02), s < 0, (.75, .72, .66))
bpy.ops.mesh.primitive_plane_add(size=200); g = bpy.data.materials.new('g'); g.use_nodes = True; g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.28, .27, .25, 1); bpy.context.object.data.materials.append(g)
s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .68, .85, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 3.4; sun.angle = .03; so = bpy.data.objects.new('s', sun); so.rotation_euler = (.75, .25, .9); bpy.context.collection.objects.link(so)
cam = bpy.data.cameras.new('c'); cam.lens = 45; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); s.camera = co
s.render.engine = 'CYCLES'; s.cycles.samples = 24; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y = 900, 640; s.view_settings.view_transform = 'AgX'
for k, at in enumerate([(6.2, 8.6, 2.6), (-7.2, -5.6, 3.4), (9.5, 1.4, 1.8)]):
    co.location = at; co.rotation_euler = (Vector((0, 1.3, 1.35)) - Vector(at)).to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = f'{out}_{k}.png'; bpy.ops.render.render(write_still=True)
