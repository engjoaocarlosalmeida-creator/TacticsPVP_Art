import os, math, bpy
from mathutils import Vector

OUT_DIR = r"J:\TacticsPVP_Art\Characters\Models3D\Base_Mixamo"

def smoothstep(edge0, edge1, x):
    t = max(0.0, min(1.0, (x - edge0) / max(edge1 - edge0, 1e-6)))
    return t * t * (3.0 - 2.0 * t)

for gender in ("F", "M"):
    src_blend = os.path.join(OUT_DIR, f"Base_Tactics_{gender}.blend")
    bpy.ops.wm.open_mainfile(filepath=src_blend)
    obj = next(o for o in bpy.context.scene.objects if o.type == "MESH")
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)

    # 1. Alongar pernas (+8%) mantendo abertura aberta (17 graus) e bracos (20 graus)
    for v in obj.data.vertices:
        z, x, y = v.co.z, v.co.x, v.co.y
        if z < 0.72:
            v.co.z = z * 1.08
        else:
            v.co.z = 0.72 * 1.08 + (z - 0.72) * 0.97

        # 2. Escala 100% UNIFORME (X, Y e Z juntos) na cabeca a partir da base do pescoco
        z_neck = 0.72 * 1.08 + (1.10 - 0.72) * 0.97
        if v.co.z > z_neck:
            w_h = smoothstep(z_neck, z_neck + 0.06, v.co.z)
            sc = 1.0 - (0.12 if gender == "F" else 0.10) * w_h
            piv = Vector((0.0, 0.005, z_neck))
            v.co = piv + (v.co - piv) * sc

        # 3. Ajuste fino de cintura e busto no feminino (F)
        if gender == "F":
            w_waist = math.exp(-((z - 0.84) / 0.07) ** 2)
            v.co.x *= (1.0 - 0.06 * w_waist)
            v.co.y *= (1.0 - 0.05 * w_waist)
            if y < -0.02 and abs(z - 0.96) < 0.075 and abs(x) < 0.11:
                bw = math.exp(-(((z - 0.96) / 0.055) ** 2 + ((abs(x) - 0.048) / 0.045) ** 2))
                v.co.y -= 0.016 * bw

    # 4. Normalizar altura exata 1.320m e pes em Z=0
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    cur_h = max(max(v.z for v in pts) - min(v.z for v in pts), 1e-4)
    sf = 1.320 / cur_h
    obj.scale = (sf, sf, sf)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    pts2 = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    obj.location = (-0.5 * (min(v.x for v in pts2) + max(v.x for v in pts2)), -0.5 * (min(v.y for v in pts2) + max(v.y for v in pts2)), -min(v.z for v in pts2))
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)

    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.symmetrize(direction="NEGATIVE_X")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.shade_smooth()

    obj.name = f"Base_Anime_Tactics_{gender}"
    blend_out = os.path.join(OUT_DIR, f"Base_Anime_Tactics_{gender}.blend")
    fbx_out = os.path.join(OUT_DIR, f"Base_Anime_Tactics_{gender}_Mixamo.fbx")
    bpy.ops.wm.save_as_mainfile(filepath=blend_out)
    bpy.ops.export_scene.fbx(filepath=fbx_out, use_selection=True, axis_forward="-Z", axis_up="Y", apply_scale_options="FBX_SCALE_ALL", use_mesh_modifiers=True)
    print(f"BASE_UNIFORME_{gender}_OK: Altura=1.320m | FBX={fbx_out}")
