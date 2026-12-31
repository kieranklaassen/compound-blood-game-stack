"""Takes triangles out of the models that have more than one sees: python art/thin.py NAME=RATIO ...  Then python art/slim.py NAME ..."""
import math, pathlib, sys
import bpy
ASSETS = pathlib.Path(__file__).resolve().parent.parent / 'assets'
for arg in sys.argv[1:]:
    name, ratio = arg.split('=')
    f = ASSETS / f'{name}.glb'
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(f))
    o = next(x for x in bpy.context.scene.objects if x.type == 'MESH')
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.remove_doubles(threshold=0.0004)
    bpy.ops.object.mode_set(mode='OBJECT')
    was = len(o.data.polygons)
    m = o.modifiers.new('thin', 'DECIMATE'); m.ratio = float(ratio)
    bpy.ops.object.modifier_apply(modifier='thin')
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
    bpy.ops.export_scene.gltf(filepath=str(f), export_format='GLB', export_yup=True, export_apply=True, export_image_format='AUTO', export_jpeg_quality=90, use_selection=True)
    print(name, was, '->', len(o.data.polygons), f.stat().st_size // 1000, 'KB')
