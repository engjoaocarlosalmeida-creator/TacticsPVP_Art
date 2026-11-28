import os, math, bpy
from mathutils import Vector, Quaternion

F_BLEND = r"J:\TacticsPVP_Art\Characters\02_Master_Rigs\MasterBody_F.blend"
bpy.ops.wm.open_mainfile(filepath=F_BLEND)

arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")
bpy.context.view_layer.objects.active = arm
arm.select_set(True)

# 1. Colocar em REST Pose para MEDIR os vertices reais do busto na malha
saved_act = arm.animation_data.action
arm.data.pose_position = 'REST'
bpy.context.view_layer.update()

mw_mesh = mesh.matrix_world
left_pts = []
right_pts = []
for v in mesh.data.vertices:
    w = mw_mesh @ v.co
    # Caixa de busca ampla no torax frontal
    if 0.86 <= w.z <= 1.06 and w.y < -0.025 and 0.012 <= abs(w.x) <= 0.115:
        if w.x > 0:
            left_pts.append(w)
        else:
            right_pts.append(w)

# Apice real (ponto mais projetado para frente: menor Y no mundo)
apex_l = min(left_pts, key=lambda p: p.y)
apex_r = min(right_pts, key=lambda p: p.y)

# Raiz anatomica na parede toracica atras e levemente acima do apice
root_l = Vector((apex_l.x * 0.88, apex_l.y + 0.048, apex_l.z + 0.012))
root_r = Vector((apex_r.x * 0.88, apex_r.y + 0.048, apex_r.z + 0.012))
breast_radius = max(0.046, abs(apex_l.x - root_l.x) + 0.042)

print(f"MEDICAO_EXATA_BUSTO_F: RootL={tuple(round(c,4) for c in root_l)} -> ApexL={tuple(round(c,4) for c in apex_l)} | Raio={round(breast_radius,4)}")

# 2. Criar Breast_L e Breast_R exatamente nessas coordenadas medidas
bpy.ops.object.mode_set(mode="EDIT")
eb = arm.data.edit_bones
spine2_eb = eb.get("mixamorig:Spine2")
for bname in ("Breast_L", "Breast_R"):
    if bname in eb:
        eb.remove(eb[bname])

mw_arm_inv = arm.matrix_world.inverted()
bl = eb.new("Breast_L")
bl.head = mw_arm_inv @ root_l
bl.tail = mw_arm_inv @ apex_l
bl.parent = spine2_eb

br = eb.new("Breast_R")
br.head = mw_arm_inv @ root_r
br.tail = mw_arm_inv @ apex_r
br.parent = spine2_eb

bpy.ops.object.mode_set(mode="OBJECT")

# 3. Pintar pesos com distancia exata ao segmento Root -> Apex (normalizado 1.0)
vg_l = mesh.vertex_groups.get("Breast_L") or mesh.vertex_groups.new(name="Breast_L")
vg_r = mesh.vertex_groups.get("Breast_R") or mesh.vertex_groups.new(name="Breast_R")
vg_l.remove([v.index for v in mesh.data.vertices])
vg_r.remove([v.index for v in mesh.data.vertices])

def dist_to_segment(p, a, b):
    ab = b - a
    len2 = ab.length_squared
    if len2 < 1e-8:
        return (p - a).length, 0.0
    t = max(0.0, min(1.0, (p - a).dot(ab) / len2))
    proj = a + ab * t
    return (p - proj).length, t

for v in mesh.data.vertices:
    w = mw_mesh @ v.co
    if w.y < root_l.y + 0.008 and abs(w.x) > 0.006:
        if w.x >= 0:
            d, t_along = dist_to_segment(w, root_l, apex_l)
            vg_target = vg_l
        else:
            d, t_along = dist_to_segment(w, root_r, apex_r)
            vg_target = vg_r

        if d < breast_radius:
            # Falloff suave radial + maior peso proximo ao apice (t_along)
            w_rad = (1.0 - (d / breast_radius)) ** 1.6
            w_tip = 0.35 + 0.65 * t_along
            w_b = min(0.95, 1.15 * w_rad * w_tip)
            if w_b > 0.02:
                rem = 1.0 - w_b
                for g in v.groups:
                    if g.group not in (vg_l.index, vg_r.index):
                        g.weight *= rem
                vg_target.add([v.index], w_b, "REPLACE")

# 4. Simular fisica real (subir/descer no mundo + balanco lateral) convertida via rotation_difference
arm.data.pose_position = 'POSE'
bpy.ops.object.mode_set(mode="POSE")
pb_spine = arm.pose.bones.get("mixamorig:Spine2")
pb_bl = arm.pose.bones.get("Breast_L")
pb_br = arm.pose.bones.get("Breast_R")
pb_bl.rotation_mode = "QUATERNION"
pb_br.rotation_mode = "QUATERNION"

for act in list(bpy.data.actions):
    if act.users == 0 and not act.use_fake_user:
        continue
    arm.animation_data.action = act
    f0, f1 = int(act.frame_range.__getitem__(0)), int(act.frame_range.__getitem__(1))
    if f1 <= f0:
        continue

    spine_pos = []
    for f in range(f0, f1 + 1):
        bpy.context.scene.frame_set(f)
        bpy.context.view_layer.update()
        spine_pos.append((arm.matrix_world @ pb_spine.head).copy())

    disp = Vector((0.0, 0.0, 0.0))
    vel = Vector((0.0, 0.0, 0.0))

    for idx, f in enumerate(range(f0, f1 + 1)):
        bpy.context.scene.frame_set(f)
        bpy.context.view_layer.update()

        p_cur = spine_pos[idx]
        p_prev = spine_pos[max(0, idx - 1)]
        p_prev2 = spine_pos[max(0, idx - 2)]
        acc = p_cur - 2.0 * p_prev + p_prev2

        # Mola amortecida 3D no espaco do mundo (inercia oposta a aceleracao do torax)
        vel = (vel - acc * 2.2 - 0.32 * disp) * 0.84
        disp = disp + vel
        if disp.length > 0.022:
            disp = disp.normalized() * 0.022

        for pb_b in (pb_bl, pb_br):
            pb_b.rotation_quaternion = Quaternion((1.0, 0.0, 0.0, 0.0))
            bpy.context.view_layer.update()
            b_mat_w = arm.matrix_world @ pb_b.matrix
            head_w = b_mat_w.translation.copy()
            b_len_w = arm.matrix_world.to_scale().x * pb_b.bone.length
            rest_dir_w = (b_mat_w.to_3x3() @ Vector((0.0, 1.0, 0.0))).normalized()
            target_tip_w = head_w + rest_dir_w * b_len_w + disp
            new_dir_w = (target_tip_w - head_w).normalized()

            rot_w = rest_dir_w.rotation_difference(new_dir_w)
            inv_q = b_mat_w.to_quaternion().inverted()
            pb_b.rotation_quaternion = inv_q @ rot_w @ b_mat_w.to_quaternion()
            pb_b.keyframe_insert(data_path="rotation_quaternion", frame=f)

bpy.ops.object.mode_set(mode="OBJECT")
arm.animation_data.action = saved_act
bpy.context.scene.frame_set(1)
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=F_BLEND)
print("BUSTO_F_MEDIDO_E_ANIMADO_COM_SUCESSO_OK")
