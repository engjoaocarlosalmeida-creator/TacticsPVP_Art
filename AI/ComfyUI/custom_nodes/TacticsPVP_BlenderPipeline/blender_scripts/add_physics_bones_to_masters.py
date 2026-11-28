import os, math, bpy
from mathutils import Vector, Quaternion

OUT_DIR = r"J:\TacticsPVP_Art\Characters\02_Master_Rigs"

def smoothstep(edge0, edge1, x):
    t = max(0.0, min(1.0, (x - edge0) / max(edge1 - edge0, 1e-6)))
    return t * t * (3.0 - 2.0 * t)

def push_outside_mesh(mesh_obj, eval_mesh, world_pt, min_clearance=0.032):
    mw = mesh_obj.matrix_world
    mw_inv = mw.inverted()
    local_pt = mw_inv @ world_pt
    hit, loc, norm, _ = eval_mesh.closest_point_on_mesh(local_pt)
    if not hit:
        return world_pt
    w_loc = mw @ loc
    w_norm = (mw.to_3x3() @ norm).normalized()
    diff = world_pt - w_loc
    signed_dist = diff.dot(w_norm)
    if signed_dist < min_clearance:
        return w_loc + w_norm * min_clearance
    return world_pt

for gender in ("F", "M"):
    fpath = os.path.join(OUT_DIR, f"MasterBody_{gender}.blend")
    bpy.ops.wm.open_mainfile(filepath=fpath)
    arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)

    # 1. Posicionar Hair_01..03 e Breast_L/R (inclinados para baixo na direcao dos mamilos)
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.data.edit_bones
    head_eb = eb.get("mixamorig:Head")
    if head_eb:
        for bname in ("Hair_03", "Hair_02", "Hair_01"):
            if bname in eb:
                eb.remove(eb[bname])
        h_len = head_eb.length
        # Base na nuca ja afastada para fora (-Z local Mixamo)
        h_base = head_eb.head + Vector((0.0, h_len * 0.25, -h_len * 0.65))
        h1 = eb.new("Hair_01"); h1.head = h_base; h1.tail = h_base + Vector((0.0, -h_len * 0.65, -h_len * 0.25)); h1.parent = head_eb
        h2 = eb.new("Hair_02"); h2.head = h1.tail.copy(); h2.tail = h1.tail + Vector((0.0, -h_len * 0.65, -h_len * 0.15)); h2.parent = h1; h2.use_connect = True
        h3 = eb.new("Hair_03"); h3.head = h2.tail.copy(); h3.tail = h2.tail + Vector((0.0, -h_len * 0.65, -h_len * 0.10)); h3.parent = h2; h3.use_connect = True

    spine2_eb = eb.get("mixamorig:Spine2")
    if gender == "F" and spine2_eb:
        for bname in ("Breast_L", "Breast_R"):
            if bname in eb:
                eb.remove(eb[bname])
        s_len = spine2_eb.length
        # Mais baixo no torax (0.30 de Spine2) e inclinado para baixo (-Y local) na direcao dos mamilos
        b_center = spine2_eb.head.lerp(spine2_eb.tail, 0.30)
        bl = eb.new("Breast_L"); bl.head = b_center + Vector((s_len * 0.28, 0.0, s_len * 0.14)); bl.tail = bl.head + Vector((s_len * 0.06, -s_len * 0.24, s_len * 0.64)); bl.parent = spine2_eb
        br = eb.new("Breast_R"); br.head = b_center + Vector((-s_len * 0.28, 0.0, s_len * 0.14)); br.tail = br.head + Vector((-s_len * 0.06, -s_len * 0.24, s_len * 0.64)); br.parent = spine2_eb

    bpy.ops.object.mode_set(mode="OBJECT")

    # 2. Simular fisica real:
    #    - Hair_01..03: gravidade + inercia + repulsao direta da superficie da malha (ponta e raiz fora das costas!)
    #    - Breast_L/R: mola amortecida viva com 2-3 rebotes naturais
    saved_act = arm.animation_data.action
    bpy.ops.object.mode_set(mode="POSE")

    for bname in ("Hair_01", "Hair_02", "Hair_03"):
        pb = arm.pose.bones.get(bname)
        if pb:
            pb.rotation_mode = "QUATERNION"
            for c in list(pb.constraints):
                pb.constraints.remove(c)

    pb_head = arm.pose.bones.get("mixamorig:Head")
    pb_h1 = arm.pose.bones.get("Hair_01")
    pb_h2 = arm.pose.bones.get("Hair_02")
    pb_h3 = arm.pose.bones.get("Hair_03")
    pb_spine = arm.pose.bones.get("mixamorig:Spine2")
    pb_bl = arm.pose.bones.get("Breast_L")
    pb_br = arm.pose.bones.get("Breast_R")
    if pb_bl and pb_br:
        pb_bl.rotation_mode = "XYZ"
        pb_br.rotation_mode = "XYZ"

    depsgraph = bpy.context.evaluated_depsgraph_get()

    for act in list(bpy.data.actions):
        if act.users == 0 and not act.use_fake_user:
            continue
        arm.animation_data.action = act
        f0, f1 = int(act.frame_range.__getitem__(0)), int(act.frame_range.__getitem__(1))
        if f1 <= f0:
            continue

        head_pos = []
        spine_pos = []
        for f in range(f0, f1 + 1):
            bpy.context.scene.frame_set(f)
            bpy.context.view_layer.update()
            head_pos.append((arm.matrix_world @ pb_head.head).copy() if pb_head else Vector())
            spine_pos.append((arm.matrix_world @ pb_spine.head).copy() if pb_spine else Vector())

        h_vel = Vector((0.0, 0.0, 0.0))
        h_lag = Vector((0.0, 0.0, 0.0))
        disp_z, vel_z = 0.0, 0.0
        disp_x, vel_x = 0.0, 0.0

        for idx, f in enumerate(range(f0, f1 + 1)):
            bpy.context.scene.frame_set(f)
            bpy.context.view_layer.update()

            # A) Cabelo: Gravidade + Inercia + Anti-Penetracao geométrica em cada elo
            if pb_head and pb_h1 and pb_h2 and pb_h3:
                hp_cur = head_pos[idx]
                hp_prev = head_pos[max(0, idx - 1)]
                hp_prev2 = head_pos[max(0, idx - 2)]
                h_acc = hp_cur - 2.0 * hp_prev + hp_prev2
                h_vel = (h_vel - h_acc * 18.0 - 0.25 * h_lag) * 0.80
                h_lag = h_lag + h_vel
                if h_lag.length > 0.55:
                    h_lag = h_lag.normalized() * 0.55

                depsgraph.update()
                eval_mesh = mesh.evaluated_get(depsgraph)
                world_down = (Vector((0.0, 0.0, -1.0)) + h_lag).normalized()

                for chain_idx, (pb_h, clear_d) in enumerate(((pb_h1, 0.032), (pb_h2, 0.042), (pb_h3, 0.052))):
                    pb_h.rotation_quaternion = Quaternion((1.0, 0.0, 0.0, 0.0))
                    bpy.context.view_layer.update()
                    bone_mat_w = arm.matrix_world @ pb_h.matrix
                    head_w = bone_mat_w.translation.copy()
                    b_len_w = (arm.matrix_world.to_scale().x) * pb_h.bone.length
                    cur_dir_w = (bone_mat_w.to_3x3() @ Vector((0.0, 1.0, 0.0))).normalized()

                    blend_g = (0.65, 0.85, 0.96).__getitem__(chain_idx)
                    target_dir_w = cur_dir_w.lerp(world_down, blend_g).normalized()
                    desired_tail_w = head_w + target_dir_w * b_len_w

                    # Empurrar a ponta para fora da malha caso toque as costas/ombros/chao
                    safe_tail_w = push_outside_mesh(mesh, eval_mesh, desired_tail_w, min_clearance=clear_d)
                    final_dir_w = (safe_tail_w - head_w).normalized()

                    rot_w = cur_dir_w.rotation_difference(final_dir_w)
                    inv_rot = bone_mat_w.to_quaternion().inverted()
                    pb_h.rotation_quaternion = inv_rot @ rot_w @ bone_mat_w.to_quaternion()
                    pb_h.keyframe_insert(data_path="rotation_quaternion", frame=f)
                    bpy.context.view_layer.update()

            # B) Busto Feminino: Boing bem vivo e visivel
            if gender == "F" and pb_spine and pb_bl and pb_br:
                p_cur = spine_pos[idx]
                p_prev = spine_pos[max(0, idx - 1)]
                p_prev2 = spine_pos[max(0, idx - 2)]
                acc = p_cur - 2.0 * p_prev + p_prev2
                vel_z = (vel_z - acc.z * 95.0 - 0.32 * disp_z) * 0.86
                disp_z = max(-0.52, min(0.52, disp_z + vel_z))
                vel_x = (vel_x - acc.x * 58.0 - 0.32 * disp_x) * 0.86
                disp_x = max(-0.34, min(0.34, disp_x + vel_x))

                pb_bl.rotation_euler = (disp_z, 0.0, disp_x)
                pb_br.rotation_euler = (disp_z, 0.0, disp_x)
                pb_bl.keyframe_insert(data_path="rotation_euler", frame=f)
                pb_br.keyframe_insert(data_path="rotation_euler", frame=f)

    bpy.ops.object.mode_set(mode="OBJECT")
    arm.animation_data.action = saved_act

    # 3. Pintar pesos do busto pequeno e NORMALIZAR todos os outros grupos do vertice (para puxar 100% da malha!)
    if gender == "F":
        arm.data.pose_position = 'REST'
        bpy.context.view_layer.update()
        vg_l = mesh.vertex_groups.get("Breast_L") or mesh.vertex_groups.new(name="Breast_L")
        vg_r = mesh.vertex_groups.get("Breast_R") or mesh.vertex_groups.new(name="Breast_R")

        for v in mesh.data.vertices:
            wco = mesh.matrix_world @ v.co
            if wco.y < -0.020 and 0.86 <= wco.z <= 1.03 and abs(wco.x) <= 0.115:
                cx = 0.048 if wco.x >= 0 else -0.048
                dx = (wco.x - cx) / 0.048
                dz = (wco.z - 0.945) / 0.055
                dy = smoothstep(-0.020, -0.058, wco.y)
                r2 = dx * dx + dz * dz
                if r2 < 1.30 and dy > 0.0:
                    w_b = min(0.92, 0.92 * math.exp(-r2 * 1.35) * dy)
                    if w_b > 0.02:
                        # Reduzir proporcionalmente TODOS os grupos anteriores (Spine1, Spine2, etc.)
                        rem_scale = 1.0 - w_b
                        for g in v.groups:
                            if g.group not in (vg_l.index, vg_r.index):
                                g.weight *= rem_scale
                        vg_target = vg_l if wco.x >= 0 else vg_r
                        vg_target.add([v.index], w_b, "REPLACE")

        arm.data.pose_position = 'POSE'

    bpy.context.scene.frame_set(1)
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=fpath)
    print(f"FISICA_COMPLETA_CORRIGIDA_{gender}_OK: Ossos={len(arm.data.bones)}")
