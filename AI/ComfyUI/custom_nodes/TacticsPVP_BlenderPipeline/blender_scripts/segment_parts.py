import sys, json, bpy, bmesh
from mathutils import Vector

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=cfg["input_glb"])

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    raise RuntimeError("Nenhuma malha encontrada.")
bpy.ops.object.select_all(action="DESELECT")
for o in meshes:
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
bpy.context.view_layer.objects.active = meshes.__getitem__(0)
if len(meshes) > 1:
    bpy.ops.object.join()

obj = bpy.context.view_layer.objects.active
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

bbox = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
min_z = min(v.z for v in bbox)
H = max(max(v.z for v in bbox) - min_z, 1e-4)

# Classificacao das 4 sub-malhas identificadas:
# 0: 01_Body_Head (rosto, pescoco, maos)
# 1: 02_Hair (cabelo e rabo de cavalo traseiro)
# 2: 03_Outfit_Upper (tronco superior / tunica / bracos)
# 3: 04_Outfit_Lower_Boots (calca, cintos e botas)
part_defs = [
    ("01_Body_Head", "MAT_Body_Head"),
    ("02_Hair", "MAT_Hair"),
    ("03_Outfit_Upper", "MAT_Outfit_Upper"),
    ("04_Outfit_Lower_Boots", "MAT_Outfit_Lower_Boots"),
]

part_indices = []
for poly in obj.data.polygons:
    c = poly.center
    rz = (c.z - min_z) / H
    is_ponytail = (rz >= 0.56) and (c.y > 0.042 * H) and (abs(c.x) < 0.14 * H)
    is_hair_crown = (rz >= 0.75) and not (c.y < -0.012 * H and abs(c.x) < 0.135 * H and rz <= 0.91)
    is_hand = (0.36 <= rz <= 0.54) and (abs(c.x) > 0.24 * H)
    if is_ponytail or is_hair_crown:
        part_indices.append(1)
    elif rz >= 0.745 or is_hand:
        part_indices.append(0)
    elif rz >= 0.44:
        part_indices.append(2)
    else:
        part_indices.append(3)

created_names = []
for idx, (mesh_name, mat_name) in enumerate(part_defs):
    sel_faces = [i for i, p in enumerate(part_indices) if p == idx]
    if not sel_faces:
        continue
    sub_data = obj.data.copy()
    sub_obj = bpy.data.objects.new(mesh_name, sub_data)
    bpy.context.collection.objects.link(sub_obj)
    bm = bmesh.new()
    bm.from_mesh(sub_data)
    bm.faces.ensure_lookup_table()
    keep = set(sel_faces)
    del_faces = [f for f in bm.faces if f.index not in keep]
    if del_faces:
        bmesh.ops.delete(bm, geom=del_faces, context="FACES")
    loose_v = [v for v in bm.verts if not v.link_edges]
    if loose_v:
        bmesh.ops.delete(bm, geom=loose_v, context="VERTS")
    bm.to_mesh(sub_data)
    bm.free()
    sub_data.update()

    mat = bpy.data.materials.new(name=mat_name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        if "Roughness" in bsdf.inputs: bsdf.inputs["Roughness"].default_value = 1.0
        if "Specular IOR Level" in bsdf.inputs: bsdf.inputs["Specular IOR Level"].default_value = 0.0
    sub_data.materials.clear()
    sub_data.materials.append(mat)
    created_names.append(mesh_name)

bpy.data.objects.remove(obj, do_unlink=True)
bpy.ops.export_scene.gltf(filepath=cfg["output_glb"], export_format="GLB", export_yup=True)
json.dump({"parts": created_names}, open(cfg["report_json"], "w", encoding="utf-8"))
