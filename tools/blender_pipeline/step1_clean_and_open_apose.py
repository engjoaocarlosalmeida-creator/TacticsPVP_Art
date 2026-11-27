import bpy, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
raw_path, clean_blend, clean_glb = argv[0], argv[1], argv[2]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=raw_path)

meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for m in meshes: m.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
if len(meshes) > 1: bpy.ops.object.join()

obj = bpy.context.active_object
obj.name = "Character_Clean"
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0008)
bpy.ops.mesh.delete_loose()
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode='OBJECT')

bbox = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
min_z, max_z = min(v.z for v in bbox), max(v.z for v in bbox)
cx, cy = (min(v.x for v in bbox) + max(v.x for v in bbox)) * 0.5, (min(v.y for v in bbox) + max(v.y for v in bbox)) * 0.5
obj.location -= Vector((cx, cy, min_z))
bpy.ops.object.transform_apply(location=True)
scale_f = 1.356 / max(max_z - min_z, 1e-4)
obj.scale = (scale_f, scale_f, scale_f)
bpy.ops.object.transform_apply(scale=True)

sm = obj.modifiers.new(name="Smooth_Surface", type='SMOOTH')
sm.factor = 0.25
sm.iterations = 3
bpy.ops.object.modifier_apply(modifier=sm.name)
bpy.ops.object.shade_smooth()

if len(obj.data.polygons) > 18000:
    dec = obj.modifiers.new(name="Decimate_Clean", type='DECIMATE')
    dec.ratio = 16000.0 / float(len(obj.data.polygons))
    bpy.ops.object.modifier_apply(modifier=dec.name)
    bpy.ops.object.shade_smooth()

os.makedirs(os.path.dirname(clean_blend), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=clean_blend)
bpy.ops.export_scene.gltf(filepath=clean_glb, export_format='GLB', export_yup=True)
print(f"ETAPA_5_CLEAN_NOVO_INTACTO_OK | POLYS: {len(obj.data.polygons)}")
