import sys, json, math, bpy
from mathutils import Vector

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
gender = str(cfg.get("gender", "F")).upper()
if gender not in ("F", "M"):
    gender = "F" if float(cfg["target_height_m"]) <= 1.38 else "M"

master_blend = rf"J:\TacticsPVP_Art\Characters\02_Master_Rigs\MasterBody_{gender}.blend"
bpy.ops.wm.open_mainfile(filepath=master_blend)

arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
base_mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")

arm.data.pose_position = 'REST'
if arm.animation_data:
    arm.animation_data.action = None
    for tr in arm.animation_data.nla_tracks:
        tr.mute = True
for pb in arm.pose.bones:
    pb.location = (0.0, 0.0, 0.0)
    pb.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
    pb.rotation_euler = (0.0, 0.0, 0.0)
    pb.scale = (1.0, 1.0, 1.0)
bpy.context.view_layer.update()

arm_scale = float(arm.scale.x)
if abs(arm_scale - 1.0) > 1e-4:
    bpy.ops.object.select_all(action="DESELECT")
    base_mesh.select_set(True)
    bpy.context.view_layer.objects.active = base_mesh
    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    bpy.ops.object.select_all(action="DESELECT")
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    for act in bpy.data.actions:
        fcurves = list(act.fcurves) if (hasattr(act, "fcurves") and act.fcurves) else []
        if not fcurves and hasattr(act, "layers"):
            for lyr in act.layers:
                for st in lyr.strips:
                    for cb in st.channelbags:
                        fcurves.extend(cb.fcurves)
        for fc in fcurves:
            if fc.data_path.endswith(".location"):
                for kp in fc.keyframe_points:
                    kp.co.y *= arm_scale
                    kp.handle_left.y *= arm_scale
                    kp.handle_right.y *= arm_scale

before = set(bpy.data.objects)
inp = cfg["input_mesh"]
if inp.lower().endswith(".obj"):
    bpy.ops.wm.obj_import(filepath=inp, forward_axis="NEGATIVE_Y", up_axis="Z")
else:
    bpy.ops.import_scene.gltf(filepath=inp)

imp_meshes = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
imp_others = [o for o in bpy.data.objects if o not in before and o.type != "MESH"]
bpy.ops.object.select_all(action="DESELECT")
for o in imp_meshes:
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.context.view_layer.objects.active = imp_meshes.__getitem__(0)
if len(imp_meshes) > 1:
    bpy.ops.object.join()

cm = bpy.context.view_layer.objects.active
cm.name = "Character_Rigged_Mesh"

pts0 = [cm.matrix_world @ Vector(c) for c in cm.bound_box]
cur_h0 = max(max(v.z for v in pts0) - min(v.z for v in pts0), 1e-4)
sf0 = float(cfg["target_height_m"]) / cur_h0
cm.scale = (sf0, sf0, sf0)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

pts1 = [cm.matrix_world @ Vector(c) for c in cm.bound_box]
cm.location = (-0.5 * (min(v.x for v in pts1) + max(v.x for v in pts1)), -0.5 * (min(v.y for v in pts1) + max(v.y for v in pts1)), -min(v.z for v in pts1))
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)

H_chk = float(cfg["target_height_m"])
top_xs = [abs(v.co.x) for v in cm.data.vertices if v.co.z > 0.85 * H_chk]
bot_xs = [abs(v.co.x) for v in cm.data.vertices if v.co.z < 0.15 * H_chk]
if (max(top_xs) if top_xs else 0.0) > (max(bot_xs) if bot_xs else 0.0) * 1.15:
    cm.rotation_euler = (math.radians(180.0), 0.0, 0.0)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)

pts_base = [base_mesh.matrix_world @ Vector(c) for c in base_mesh.bound_box]
base_front_y = min(v.y for v in pts_base)
pts_cm = [cm.matrix_world @ Vector(c) for c in cm.bound_box]
if abs(max(v.y for v in pts_cm)) > abs(min(v.y for v in pts_cm)) * 1.15 and abs(base_front_y) > abs(max(v.y for v in pts_base)):
    cm.rotation_euler = (0.0, 0.0, math.radians(180.0))
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)

pts2 = [cm.matrix_world @ Vector(c) for c in cm.bound_box]
cm.location = (-0.5 * (min(v.x for v in pts2) + max(v.x for v in pts2)), -0.5 * (min(v.y for v in pts2) + max(v.y for v in pts2)), -min(v.z for v in pts2))
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)

cm.vertex_groups.clear()
for vg in base_mesh.vertex_groups:
    cm.vertex_groups.new(name=vg.name)

dt = cm.modifiers.new(name="WeightTransfer", type="DATA_TRANSFER")
dt.object = base_mesh
dt.use_vert_data = True
dt.data_types_verts = {"VGROUP_WEIGHTS"}
dt.vert_mapping = "POLYINTERP_NEAREST"
bpy.ops.object.modifier_apply(modifier=dt.name)

H_lim = float(cfg["target_height_m"])
head_vg = cm.vertex_groups.get("mixamorig:Head")
h1_vg = cm.vertex_groups.get("Hair_01")
h2_vg = cm.vertex_groups.get("Hair_02")
h3_vg = cm.vertex_groups.get("Hair_03")

if head_vg:
    other_vgs = [vg for vg in cm.vertex_groups if vg.name not in ("mixamorig:Head", "Hair_01", "Hair_02", "Hair_03")]
    for v in cm.data.vertices:
        rz = v.co.z / max(H_lim, 1e-4)
        is_head = rz >= 0.785
        is_long_hair = (0.50 <= rz < 0.86) and (v.co.y > 0.045 * H_lim) and (abs(v.co.x) < 0.13 * H_lim)
        if is_head or is_long_hair:
            for vg in other_vgs:
                vg.remove([v.index])
            if is_long_hair and h1_vg and h2_vg and h3_vg and rz < 0.82:
                t_hair = max(0.0, min(1.0, (0.82 - rz) / 0.30))
                w_head = max(0.0, 1.0 - t_hair * 2.4)
                w_h1 = max(0.0, 1.0 - abs(t_hair - 0.30) * 3.0)
                w_h2 = max(0.0, 1.0 - abs(t_hair - 0.65) * 3.0)
                w_h3 = max(0.0, (t_hair - 0.55) * 2.2)
                tot = max(w_head + w_h1 + w_h2 + w_h3, 1e-5)
                head_vg.add([v.index], w_head / tot, "REPLACE")
                h1_vg.add([v.index], w_h1 / tot, "REPLACE")
                h2_vg.add([v.index], w_h2 / tot, "REPLACE")
                h3_vg.add([v.index], w_h3 / tot, "REPLACE")
            else:
                head_vg.add([v.index], 1.0, "REPLACE")

def dist_to_seg(p, a, b):
    ab = b - a
    l2 = ab.length_squared
    if l2 < 1e-8:
        return (p - a).length
    t = max(0.0, min(1.0, (p - a).dot(ab) / l2))
    proj = a + t * ab
    return (p - proj).length

arm_bone_objs = [b for b in arm.data.bones if any(k in b.name for k in ("Shoulder", "Arm", "Hand", "Finger"))]
body_leg_bone_objs = [b for b in arm.data.bones if any(k in b.name for k in ("Hips", "Spine", "UpLeg", "Leg", "Foot", "Toe"))]

arm_segs = [(b.head_local.copy(), b.tail_local.copy(), b.name) for b in arm_bone_objs]
body_leg_segs = [(b.head_local.copy(), b.tail_local.copy(), b.name) for b in body_leg_bone_objs]

arm_vgs = [vg for vg in cm.vertex_groups if any(k in vg.name for k in ("Shoulder", "Arm", "Hand", "Finger"))]
body_leg_vgs = [vg for vg in cm.vertex_groups if any(k in vg.name for k in ("Hips", "Spine", "UpLeg", "Leg", "Foot", "Toe"))]

for v in cm.data.vertices:
    rz = v.co.z / max(H_lim, 1e-4)
    if rz < 0.785:
        p = v.co
        d_arm = min((dist_to_seg(p, a, b) for a, b, _ in arm_segs), default=1e9) if arm_segs else 1e9
        d_body = min((dist_to_seg(p, a, b) for a, b, _ in body_leg_segs), default=1e9) if body_leg_segs else 1e9

        if d_arm < d_body * 0.92:
            for vg in body_leg_vgs:
                try:
                    vg.remove([v.index])
                except RuntimeError:
                    pass
            has_w = False
            for vg in arm_vgs:
                try:
                    if vg.weight(v.index) > 0.0:
                        has_w = True
                        break
                except RuntimeError:
                    pass
            if not has_w and arm_segs:
                best_bone = min(arm_segs, key=lambda sb: dist_to_seg(p, sb[0], sb[1]))[2]
                target_vg = cm.vertex_groups.get(best_bone)
                if target_vg:
                    target_vg.add([v.index], 1.0, "REPLACE")
        else:
            for vg in arm_vgs:
                try:
                    vg.remove([v.index])
                except RuntimeError:
                    pass
            has_w = False
            for vg in body_leg_vgs:
                try:
                    if vg.weight(v.index) > 0.0:
                        has_w = True
                        break
                except RuntimeError:
                    pass
            if not has_w and body_leg_segs:
                best_bone = min(body_leg_segs, key=lambda sb: dist_to_seg(p, sb[0], sb[1]))[2]
                target_vg = cm.vertex_groups.get(best_bone)
                if target_vg:
                    target_vg.add([v.index], 1.0, "REPLACE")

bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4)
bpy.ops.object.vertex_group_normalize_all(group_select_mode="ALL", lock_active=False)
bpy.ops.object.mode_set(mode="OBJECT")

cm.parent = arm
amod = cm.modifiers.new(name="Armature", type="ARMATURE")
amod.object = arm

bpy.data.objects.remove(base_mesh, do_unlink=True)
for o in imp_others:
    bpy.data.objects.remove(o, do_unlink=True)

arm.data.pose_position = 'POSE'
if not arm.animation_data:
    arm.animation_data_create()
for tr in list(arm.animation_data.nla_tracks):
    arm.animation_data.nla_tracks.remove(tr)

all_acts = [a for a in bpy.data.actions if a.users > 0 or a.use_fake_user]
all_acts.sort(key=lambda a: (0 if a.name == "Idle" else 1, a.name))

for act in all_acts:
    tr = arm.animation_data.nla_tracks.new()
    tr.name = act.name
    tr.mute = (act.name != "Idle")
    f0, f1 = int(act.frame_range.__getitem__(0)), int(act.frame_range.__getitem__(1))
    if f1 <= f0:
        f1 = f0 + 30
    st = tr.strips.new(act.name, 1, act)
    st.action_frame_start = f0
    st.action_frame_end = f1

if bpy.data.actions.get("Idle"):
    arm.animation_data.action = bpy.data.actions.get("Idle")
bpy.context.scene.frame_set(1)

bpy.ops.object.select_all(action="DESELECT")
arm.select_set(True)
cm.select_set(True)
bpy.ops.export_scene.gltf(filepath=cfg["output_glb"], export_format="GLB", use_selection=True, export_yup=True, export_skins=True, export_animations=True, export_nla_strips=True)
json.dump({"bone_count": len(arm.data.bones), "skin_status": f"SINGLE_MESH_{gender}_OK", "height_m": float(cfg["target_height_m"])}, open(cfg["report_json"], "w", encoding="utf-8"))
