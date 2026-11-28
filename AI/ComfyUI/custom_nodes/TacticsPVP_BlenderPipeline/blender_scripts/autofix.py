import sys, os, json, math, bpy, bmesh
from mathutils import Vector

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
bpy.ops.wm.read_factory_settings(use_empty=True)

inp = cfg["input_mesh"]
if inp.lower().endswith(".obj"):
    bpy.ops.wm.obj_import(filepath=inp, forward_axis="NEGATIVE_Y", up_axis="Z")
else:
    bpy.ops.import_scene.gltf(filepath=inp)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    raise RuntimeError("Nenhuma malha encontrada.")

bpy.ops.object.select_all(action="DESELECT")
for o in meshes:
    o.select_set(True)
bpy.context.view_layer.objects.active = meshes.__getitem__(0)
if len(meshes) > 1:
    bpy.ops.object.join()

obj = bpy.context.view_layer.objects.active
obj.name = "Character_Mesh"
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
faces_before = len(obj.data.polygons)

# Garantir que o personagem esteja 100% em pe no eixo Z (Z-up)
pts0 = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
dx0 = max(v.x for v in pts0) - min(v.x for v in pts0)
dy0 = max(v.y for v in pts0) - min(v.y for v in pts0)
dz0 = max(v.z for v in pts0) - min(v.z for v in pts0)
if dy0 > dz0 * 1.15:
    obj.rotation_euler = (math.radians(90.0), 0.0, 0.0)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)

bm = bmesh.new()
bm.from_mesh(obj.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=cfg.get("merge_distance", 0.001))
loose_v = [v for v in bm.verts if not v.link_edges]
if loose_v:
    bmesh.ops.delete(bm, geom=loose_v, context="VERTS")
boundary_edges = [e for e in bm.edges if e.is_boundary]
holes_filled = len(bmesh.ops.holes_fill(bm, edges=boundary_edges, sides=8).get("faces", [])) if boundary_edges else 0

geom_all = list(bm.verts) + list(bm.edges) + list(bm.faces)
bmesh.ops.symmetrize(bm, input=geom_all, direction="-X", dist=0.002)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(obj.data)
bm.free()
obj.data.update()

if len(obj.data.polygons) > 24000:
    dec = obj.modifiers.new("PolyBudget", "DECIMATE")
    dec.ratio = 22000.0 / float(len(obj.data.polygons))
    bpy.ops.object.modifier_apply(modifier=dec.name)

bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.tris_convert_to_quads(face_threshold=0.75, shape_threshold=0.75, uvs=True)
bpy.ops.mesh.vertices_smooth(factor=0.30, repeat=max(1, int(cfg.get("smooth_iterations", 2))))
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.shade_smooth()

wn = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
wn.keep_sharp = True
bpy.ops.object.modifier_apply(modifier=wn.name)

bbox = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
cur_h = max(max(v.z for v in bbox) - min(v.z for v in bbox), 1e-4)
sf = float(cfg["target_height_m"]) / cur_h
obj.scale = (sf, sf, sf)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

bbox2 = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
obj.location = (-0.5 * (min(v.x for v in bbox2) + max(v.x for v in bbox2)), -0.5 * (min(v.y for v in bbox2) + max(v.y for v in bbox2)), -min(v.z for v in bbox2))
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)

if str(cfg.get("gender", "F")).upper() == "F":
    H_w = float(cfg["target_height_m"])
    for v in obj.data.vertices:
        rz = v.co.z / max(H_w, 1e-4)
        if 0.50 <= rz <= 0.68:
            t = math.sin(((rz - 0.50) / 0.18) * math.pi)
            v.co.x *= (1.0 - 0.10 * t)
            v.co.y *= (1.0 - 0.08 * t)
    obj.data.update()

faces_after = len(obj.data.polygons)
final_pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
final_w = max(v.x for v in final_pts) - min(v.x for v in final_pts)
final_d = max(v.y for v in final_pts) - min(v.y for v in final_pts)
final_h = max(v.z for v in final_pts)

bpy.ops.wm.obj_export(filepath=cfg["output_obj"], export_selected_objects=True, forward_axis="NEGATIVE_Y", up_axis="Z", export_materials=False)
json.dump({"faces_before": faces_before, "faces_after": faces_after, "holes_filled": holes_filled, "w": float(final_w), "d": float(final_d), "h": float(final_h)}, open(cfg["report_json"], "w", encoding="utf-8"))

