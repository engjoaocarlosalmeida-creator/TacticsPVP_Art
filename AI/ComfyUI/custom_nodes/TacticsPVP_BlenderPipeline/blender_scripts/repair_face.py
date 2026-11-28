import sys, json, bpy

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=cfg["input_glb"])

obj = next(o for o in bpy.data.objects if o.type == "MESH")
img = next((i for i in bpy.data.images if i.size[0] > 0 and i.size[1] > 0), None)
if not img:
    raise RuntimeError("Nenhuma textura encontrada no GLB.")

if cfg["mode"] == "dump":
    img.filepath_raw = cfg["tex_png"]
    img.file_format = "PNG"
    img.save()
    uv_l = obj.data.uv_layers.active.data
    front_verts = [v.co for v in obj.data.vertices if v.co.y < 0.02 and abs(v.co.x) < 0.14]
    max_z = max((v.z for v in front_verts), default=1.35)
    min_z = min((v.z for v in obj.data.vertices), default=0.0)
    tris = []
    for p in obj.data.polygons:
        if p.normal.y < -0.50 and len(p.loop_indices) >= 3:
            cz = p.center.z
            if (min_z + 0.76 * (max_z - min_z)) <= cz <= (min_z + 0.92 * (max_z - min_z)) and abs(p.center.x) < 0.11:
                vs = [[obj.data.vertices[obj.data.loops[li].vertex_index].co.x, obj.data.vertices[obj.data.loops[li].vertex_index].co.z] for li in p.loop_indices[:3]]
                us = [[uv_l[li].uv.x, uv_l[li].uv.y] for li in p.loop_indices[:3]]
                tris.append((vs, us))
    json.dump({"tris": tris, "min_z": min_z, "max_z": max_z}, open(cfg["dump_json"], "w", encoding="utf-8"))
else:
    img.filepath = cfg["tex_png"]
    img.reload()
    img.pack()
    bpy.ops.export_scene.gltf(filepath=cfg["output_glb"], export_format="GLB", export_yup=True)
