import sys, json, bpy
from mathutils import Vector

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1], "r", encoding="utf-8"))
gender = str(cfg.get("gender", "F")).upper()
if gender not in ("F", "M"):
    gender = "F" if float(cfg["target_height_m"]) <= 1.38 else "M"

master_blend = rf"J:\TacticsPVP_Art\Characters\02_Master_Rigs\MasterBody_{gender}.blend"
bpy.ops.wm.open_mainfile(filepath=master_blend)

arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
arm.data.pose_position = 'REST'
bpy.context.view_layer.update()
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
base_mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")

before = set(bpy.data.objects)
inp = cfg["input_mesh"]
if inp.lower().endswith(".obj"):
    bpy.ops.wm.obj_import(filepath=inp, forward_axis="NEGATIVE_Y", up_axis="Z")
else:
    bpy.ops.import_scene.gltf(filepath=inp)

imp_meshes = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
imp_others = [o for o in bpy.data.objects if o not in before and o.type != "MESH"]
if not imp_meshes:
    raise RuntimeError("Nenhuma malha importada para rigging.")

bpy.ops.object.select_all(action="DESELECT")
for o in imp_meshes:
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.context.view_layer.objects.active = imp_meshes.__getitem__(0)
if len(imp_meshes) > 1:
    bpy.ops.object.join()

import math
cm = bpy.context.view_layer.objects.active
cm.name = "Character_Rigged_Mesh"
cm.rotation_euler = (0.0, math.radians(180.0), 0.0)
bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)

pts = [cm.matrix_world @ Vector(c) for c in cm.bound_box]
cur_h = max(max(v.z for v in pts) - min(v.z for v in pts), 1e-4)
sf = float(cfg["target_height_m"]) / cur_h
cm.scale = (sf, sf, sf)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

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
if head_vg:
    other_vgs = [vg for vg in cm.vertex_groups if vg.name != "mixamorig:Head"]
    for v in cm.data.vertices:
        is_head = v.co.z >= 0.78 * H_lim
        is_ponytail = (v.co.z >= 0.56 * H_lim) and (v.co.y > 0.045 * H_lim) and (abs(v.co.x) < 0.14 * H_lim)
        if is_head or is_ponytail:
            for vg in other_vgs:
                vg.remove([v.index])
            head_vg.add([v.index], 1.0, "REPLACE")

bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
bpy.ops.object.vertex_group_smooth(group_select_mode="ALL", factor=0.45, repeat=3)
bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4)
bpy.ops.object.mode_set(mode="OBJECT")

arm_vgs = [vg for vg in cm.vertex_groups if any(k in vg.name for k in ("Shoulder", "Arm", "Hand"))]
torso_vgs = [vg for vg in cm.vertex_groups if any(k in vg.name for k in ("Hips", "Spine", "UpLeg", "Leg"))]
for v in cm.data.vertices:
    rz = v.co.z / max(H_lim, 1e-4)
    if 0.35 <= rz <= 0.78:
        if abs(v.co.x) < 0.135 * H_lim:
            for vg in arm_vgs: vg.remove([v.index])
        else:
            for vg in torso_vgs: vg.remove([v.index])

cm.parent = arm
amod = cm.modifiers.new(name="Armature", type="ARMATURE")
amod.object = arm

bpy.data.objects.remove(base_mesh, do_unlink=True)
for o in imp_others:
    bpy.data.objects.remove(o, do_unlink=True)

if arm.animation_data:
    for tr in arm.animation_data.nla_tracks:
        tr.mute = False
arm.data.pose_position = 'POSE'
if arm.animation_data and bpy.data.actions.get('Idle'):
    arm.animation_data.action = bpy.data.actions.get('Idle')
bpy.context.scene.frame_set(1)

bpy.ops.object.select_all(action="DESELECT")
arm.select_set(True)
cm.select_set(True)
bpy.ops.export_scene.gltf(filepath=cfg["output_glb"], export_format="GLB", use_selection=True, export_yup=True, export_skins=True, export_animations=True, export_nla_strips=True)

json.dump({"bone_count": len(arm.data.bones), "skin_status": f"SINGLE_MESH_{gender}_OK", "height_m": float(cfg["target_height_m"])}, open(cfg["report_json"], "w", encoding="utf-8"))





