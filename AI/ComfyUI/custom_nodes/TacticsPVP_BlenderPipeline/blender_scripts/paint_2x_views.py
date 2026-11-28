import sys, os, json, bpy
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
    raise RuntimeError("Nenhuma malha encontrada para pintura 2x.")

bpy.ops.object.select_all(action="DESELECT")
for o in meshes:
    o.select_set(True)
bpy.context.view_layer.objects.active = meshes.__getitem__(0)
if len(meshes) > 1:
    bpy.ops.object.join()

obj = bpy.context.view_layer.objects.active
obj.name = "Character_Mesh"
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

if not cfg.get("apply_texture"):
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=1.22, island_margin=0.008, area_weight=0.0, correct_aspect=True, scale_to_bounds=True)
    bpy.ops.object.mode_set(mode="OBJECT")

    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    min_x, max_x = min(v.x for v in pts), max(v.x for v in pts)
    min_y, max_y = min(v.y for v in pts), max(v.y for v in pts)
    min_z, max_z = min(v.z for v in pts), max(v.z for v in pts)

    me = obj.data
    uv_layer = me.uv_layers.active.data
    mw = obj.matrix_world
    nmat = mw.to_3x3().inverted().transposed()
    dump_tris = []
    for poly in me.polygons:
        if len(poly.loop_indices) < 3:
            continue
        wn = (nmat @ poly.normal).normalized()
        l0 = poly.loop_indices.__getitem__(0)
        for k in range(1, len(poly.loop_indices) - 1):
            l1 = poly.loop_indices.__getitem__(k)
            l2 = poly.loop_indices.__getitem__(k + 1)
            vs, us = [], []
            for li in (l0, l1, l2):
                wco = mw @ me.vertices[me.loops[li].vertex_index].co
                vs.append([float(wco.x), float(wco.y), float(wco.z)])
                uv = uv_layer[li].uv
                us.append([float(uv.x), float(uv.y)])
            dump_tris.append({"vs": vs, "us": us, "n": [float(wn.x), float(wn.y), float(wn.z)]})

    bpy.ops.wm.obj_export(filepath=cfg["uv_obj"], export_selected_objects=True, forward_axis="NEGATIVE_Y", up_axis="Z", export_uv=True, export_normals=True, export_materials=False)
    json.dump({
        "bounds": {"min_x": float(min_x), "max_x": float(max_x), "min_y": float(min_y), "max_y": float(max_y), "min_z": float(min_z), "max_z": float(max_z)},
        "tris": dump_tris,
    }, open(cfg["dump_json"], "w", encoding="utf-8"))
else:
    img_bl = bpy.data.images.load(cfg["tex_png"], check_existing=True)
    img_bl.colorspace_settings.name = "sRGB"
    mat = bpy.data.materials.new(name="MAT_Character_Unlit")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out_n = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex_n = nt.nodes.new("ShaderNodeTexImage")
    tex_n.image = img_bl
    if "Roughness" in bsdf.inputs: bsdf.inputs["Roughness"].default_value = 1.0
    if "Specular IOR Level" in bsdf.inputs: bsdf.inputs["Specular IOR Level"].default_value = 0.0
    if "Emission Strength" in bsdf.inputs: bsdf.inputs["Emission Strength"].default_value = 0.15
    nt.links.new(tex_n.outputs["Color"], bsdf.inputs["Base Color"])
    if "Emission Color" in bsdf.inputs:
        nt.links.new(tex_n.outputs["Color"], bsdf.inputs["Emission Color"])
    nt.links.new(bsdf.outputs["BSDF"], out_n.inputs["Surface"])
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    bpy.ops.wm.obj_export(filepath=cfg["output_obj"], export_selected_objects=True, forward_axis="NEGATIVE_Y", up_axis="Z", export_uv=True, export_normals=True, export_materials=True)

