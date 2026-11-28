import os, math, bpy
from mathutils import Vector, Matrix

SRC_BLEND = r"J:\TacticsPVP_Art\Characters\Models3D\human-base-meshes-bundle-v1.4.1\human-base-meshes-bundle-v1.4.1\human_base_meshes_bundle.blend"
OUT_DIR = r"J:\TacticsPVP_Art\Characters\Models3D\Base_Mixamo"

def smoothstep(edge0, edge1, x):
    t = max(0.0, min(1.0, (x - edge0) / max(edge1 - edge0, 1e-6)))
    return t * t * (3.0 - 2.0 * t)

for gender, obj_name in (("F", "GEO-body_female_stylized"), ("M", "GEO-body_male_stylized")):
    bpy.ops.wm.open_mainfile(filepath=SRC_BLEND)
    target = bpy.data.objects.get(obj_name)
    for o in list(bpy.data.objects):
        if o != target:
            bpy.data.objects.remove(o, do_unlink=True)
    for c in list(bpy.data.collections):
        bpy.data.collections.remove(c)

    bpy.context.scene.collection.objects.link(target)
    bpy.context.view_layer.objects.active = target
    target.select_set(True)

    if target.animation_data:
        target.animation_data_clear()
    for m in list(target.modifiers):
        if m.type == "SUBSURF":
            bpy.ops.object.modifier_apply(modifier=m.name)
        else:
            target.modifiers.remove(m)

    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    pts = [target.matrix_world @ Vector(c) for c in target.bound_box]
    cur_h = max(max(v.z for v in pts) - min(v.z for v in pts), 1e-4)
    sf0 = 1.350 / cur_h
    target.scale = (sf0, sf0, sf0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    pts0 = [target.matrix_world @ Vector(c) for c in target.bound_box]
    target.location = (-0.5 * (min(v.x for v in pts0) + max(v.x for v in pts0)), -0.5 * (min(v.y for v in pts0) + max(v.y for v in pts0)), -min(v.z for v in pts0))
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)

    # 1. Bracos abertos em 20 graus (aprovado)
    sh_z = 1.065
    sh_x = 0.130 if gender == "F" else 0.150
    hip_guard_x = 0.168 if gender == "F" else 0.178
    ang_arm = math.radians(20.0)
    for v in target.data.vertices:
        ax = abs(v.co.x)
        in_shoulder = (v.co.z >= 0.86 and v.co.z <= 1.14 and ax >= sh_x - 0.02)
        in_forearm_hand = (v.co.z >= 0.45 and v.co.z < 0.86 and ax >= hip_guard_x)
        if in_shoulder or in_forearm_hand:
            sign = 1.0 if v.co.x >= 0 else -1.0
            w_arm = 1.0 if ax >= hip_guard_x else smoothstep(sh_x - 0.02, sh_x + 0.035, ax)
            piv = Vector((sign * sh_x, 0.0, sh_z))
            rot = Matrix.Translation(piv) @ Matrix.Rotation(-sign * ang_arm * w_arm, 4, 'Y') @ Matrix.Translation(-piv)
            v.co = rot @ v.co

    # 2. Pernas abertas em 17 graus (7 + 10) com transicao 100% continua sem degrau na coxa
    hip_z = 0.680
    hip_x = 0.072 if gender == "F" else 0.076
    ang_leg = math.radians(17.0)
    seam_vg = target.vertex_groups.new(name="LegSeamSmooth")
    seam_indices = []
    for v in target.data.vertices:
        ax = abs(v.co.x)
        if v.co.z <= 0.76 and ax < hip_guard_x:
            sign = 1.0 if v.co.x >= 0 else -1.0
            w_z = 1.0 - smoothstep(0.42, 0.76, v.co.z)
            w_x = smoothstep(0.002, 0.022, ax)
            w_leg = w_z * w_x
            if w_leg > 0.0:
                piv = Vector((sign * hip_x, 0.0, hip_z))
                rot = Matrix.Translation(piv) @ Matrix.Rotation(-sign * ang_leg * w_leg, 4, 'Y') @ Matrix.Translation(-piv)
                v.co = rot @ v.co
            if 0.42 <= v.co.z <= 0.74:
                seam_indices.append(v.index)
    if seam_indices:
        seam_vg.add(seam_indices, 1.0, "REPLACE")
        sm = target.modifiers.new("SmoothHip", "SMOOTH")
        sm.vertex_group = seam_vg.name
        sm.factor = 0.45
        sm.iterations = 4
        bpy.ops.object.modifier_apply(modifier=sm.name)
    target.vertex_groups.clear()

    pts1 = [target.matrix_world @ Vector(c) for c in target.bound_box]
    cur_h1 = max(max(v.z for v in pts1) - min(v.z for v in pts1), 1e-4)
    sf1 = 1.350 / cur_h1
    target.scale = (sf1, sf1, sf1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    pts2 = [target.matrix_world @ Vector(c) for c in target.bound_box]
    target.location = (-0.5 * (min(v.x for v in pts2) + max(v.x for v in pts2)), -0.5 * (min(v.y for v in pts2) + max(v.y for v in pts2)), -min(v.z for v in pts2))
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)

    # Fechar buracos das orbitas oculares (malha 100% estanque) + simetria
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.fill_holes(sides=32)
    bpy.ops.mesh.quads_convert_to_tris(quad_method="BEAUTY", ngon_method="BEAUTY")
    bpy.ops.mesh.tris_convert_to_quads()
    bpy.ops.mesh.symmetrize(direction="NEGATIVE_X")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.shade_smooth()

    target.name = f"Base_Tactics_{gender}"
    blend_out = os.path.join(OUT_DIR, f"Base_Tactics_{gender}.blend")
    fbx_out = os.path.join(OUT_DIR, f"Base_Tactics_{gender}_Mixamo.fbx")
    bpy.ops.wm.save_as_mainfile(filepath=blend_out)
    bpy.ops.export_scene.fbx(filepath=fbx_out, use_selection=True, axis_forward="-Z", axis_up="Y", apply_scale_options="FBX_SCALE_ALL", use_mesh_modifiers=True)
    print(f"BASE_17DEG_LISA_{gender}_OK: Faces={len(target.data.polygons)} | FBX={fbx_out}")


