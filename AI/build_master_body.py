import bpy, mathutils, os

def build_master(src_blend, out_blend, target_h=1.35):
    bpy.ops.wm.open_mainfile(filepath=src_blend)
    arm = next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None)
    meshes = [o for o in bpy.data.objects if o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for m in meshes: m.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    if len(meshes) > 1: bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    body.name = "MasterBody_Mesh"

    ref = body.copy(); ref.data = body.data.copy(); ref.name = "Ref_Original"
    bpy.context.collection.objects.link(ref)

    for mod in list(body.modifiers):
        if mod.type != 'ARMATURE': body.modifiers.remove(mod)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.tris_convert_to_quads(face_threshold=0.75, shape_threshold=0.75)
    bpy.ops.mesh.vertices_smooth(factor=0.35, repeat=2)
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.shade_smooth()

    wn = body.modifiers.new("WeightedNormal", 'WEIGHTED_NORMAL'); wn.keep_sharp = True
    bpy.ops.object.modifier_apply(modifier=wn.name)

    bbox = [body.matrix_world @ mathutils.Vector(c) for c in body.bound_box]
    cur_h = max(max(v.z for v in bbox) - min(v.z for v in bbox), 0.001)
    factor = target_h / cur_h
    targets = [arm] if arm else [body]
    for obj in targets: obj.scale *= factor
    bpy.context.view_layer.update()
    bbox2 = [body.matrix_world @ mathutils.Vector(c) for c in body.bound_box]
    dz = -min(v.z for v in bbox2)
    for obj in targets: obj.location.z += dz
    bpy.ops.object.select_all(action='DESELECT')
    for obj in targets: obj.select_set(True)
    bpy.context.view_layer.objects.active = targets[0]
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    mat_skin = bpy.data.materials.get("MAT_Pele") or bpy.data.materials.new("MAT_Pele")
    mat_face = bpy.data.materials.get("MAT_Rosto") or bpy.data.materials.new("MAT_Rosto")
    body.data.materials.clear()
    body.data.materials.append(mat_skin); body.data.materials.append(mat_face)
    for poly in body.data.polygons:
        c = poly.center
        poly.material_index = 1 if (c.z >= target_h * 0.72 and c.y < -0.02 and abs(c.x) < target_h * 0.14) else 0

    if arm:
        dt = body.modifiers.new("TransferWeights", 'DATA_TRANSFER')
        dt.object = ref; dt.use_vert_data = True; dt.data_types_verts = {'VGROUP_WEIGHTS'}; dt.vert_mapping = 'POLYINTERP_NEAREST'
        bpy.context.view_layer.objects.active = body
        bpy.ops.object.modifier_apply(modifier=dt.name)
        bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
        bpy.ops.object.vertex_group_smooth(group_select_mode='ALL', factor=0.45, repeat=3)
        bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4)
        bpy.ops.object.mode_set(mode='OBJECT')

    bpy.data.objects.remove(ref, do_unlink=True)
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print("OK MASTER:", out_blend, "| Ossos:", len(arm.data.bones) if arm else 0, "| Acoes:", [a.name for a in bpy.data.actions])

d = r"J:\TacticsPVP_Art\Characters\Models3D"
build_master(os.path.join(d, "BaseBody_F_rigged.blend"), os.path.join(d, "MasterBody_F.blend"))
build_master(os.path.join(d, "BaseBody_M_rigged.blend"), os.path.join(d, "MasterBody_M.blend"))
