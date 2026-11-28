import os, glob, bpy
from mathutils import Vector

RIG_DIR = r"J:\TacticsPVP_Art\Characters\01_Base_Library\Mixamo_FBX"
OUT_DIR = r"J:\TacticsPVP_Art\Characters\02_Master_Rigs"

anim_files = sorted(glob.glob(os.path.join(RIG_DIR, "Base_Anime_Tactics_F_Mixamo_*.fbx")))
if not anim_files:
    raise RuntimeError(f"Nenhum FBX animado encontrado em {RIG_DIR}")

bpy.ops.wm.read_factory_settings(use_empty=True)
base_fbx = os.path.join(RIG_DIR, "Base_Anime_Tactics_M_Mixamo_Idle.fbx")
bpy.ops.import_scene.fbx(filepath=base_fbx)

arm = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
mesh = next((o for o in bpy.context.scene.objects if o.type == "MESH"), None)
if mesh is None:
    raise RuntimeError("Base_Anime_Tactics_M_Mixamo_Idle.fbx veio sem malha (Without Skin). Baixe com With Skin no Mixamo.")

arm.name = "Armature_Master_M"
mesh.name = "BaseBody_M"

for act in list(bpy.data.actions):
    bpy.data.actions.remove(act)
arm.animation_data_create()

# Normalizar altura exata 1.350m e pes em Z=0 na Rest Pose
bpy.ops.object.select_all(action="DESELECT")
arm.select_set(True)
mesh.select_set(True)
bpy.context.view_layer.objects.active = arm
arm.data.pose_position = 'REST'
bpy.context.view_layer.update()

pts = [mesh.matrix_world @ Vector(c) for c in mesh.bound_box]
sf = 1.350 / max(max(v.z for v in pts) - min(v.z for v in pts), 1e-4)
arm.scale = (arm.scale.x * sf, arm.scale.y * sf, arm.scale.z * sf)
bpy.context.view_layer.update()
pts2 = [mesh.matrix_world @ Vector(c) for c in mesh.bound_box]
arm.location = (
    arm.location.x - 0.5 * (min(v.x for v in pts2) + max(v.x for v in pts2)),
    arm.location.y - 0.5 * (min(v.y for v in pts2) + max(v.y for v in pts2)),
    arm.location.z - min(v.z for v in pts2),
)
bpy.context.view_layer.update()
arm.data.pose_position = 'POSE'

# Transferir cada animacao de F para M por Visual Keying (imune a diferenca de Bone Roll)
collected = []
idle_act = None
for fbx_p in anim_files:
    stem = os.path.splitext(os.path.basename(fbx_p)).__getitem__(0)
    raw_name = stem.replace("Base_Anime_Tactics_F_Mixamo_", "")
    act_name = "hit" if raw_name.lower() in ("hit", "hitg") else raw_name

    before_objs = set(bpy.data.objects)
    before_acts = set(bpy.data.actions)
    bpy.ops.import_scene.fbx(filepath=fbx_p)
    new_objs = [o for o in bpy.data.objects if o not in before_objs]
    new_acts = [a for a in bpy.data.actions if a not in before_acts]
    src_arm = next((o for o in new_objs if o.type == "ARMATURE"), None)

    if src_arm and new_acts:
        src_act = new_acts.__getitem__(0)
        f_start = int(src_act.frame_range.__getitem__(0))
        f_end = int(src_act.frame_range.__getitem__(1))
        if f_end <= f_start:
            f_end = f_start + 30

        bpy.ops.object.select_all(action="DESELECT")
        arm.select_set(True)
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode="POSE")
        temp_cons = []
        for pb in arm.pose.bones:
            pb.select = True
            if pb.name in src_arm.pose.bones:
                # Manter apenas rotacao nos membros/tronco e copiar localizacao proporcional so no Hips
                if pb.name == "mixamorig:Hips":
                    c = pb.constraints.new("COPY_TRANSFORMS")
                else:
                    c = pb.constraints.new("COPY_ROTATION")
                c.target = src_arm
                c.subtarget = pb.name
                temp_cons.append((pb, c))

        bpy.ops.nla.bake(
            frame_start=f_start,
            frame_end=f_end,
            only_selected=True,
            visual_keying=True,
            clear_constraints=False,
            use_current_action=False,
            bake_types={'POSE'},
        )
        baked_act = arm.animation_data.action
        baked_act.name = act_name
        baked_act.use_fake_user = True
        collected.append(act_name)
        if act_name == "Idle":
            idle_act = baked_act

        for pb, c in temp_cons:
            pb.constraints.remove(c)
        bpy.ops.object.mode_set(mode="OBJECT")

    for o in new_objs:
        bpy.data.objects.remove(o, do_unlink=True)
    for a in new_acts:
        if a.name in bpy.data.actions:
            bpy.data.actions.remove(a)

arm.animation_data.action = idle_act
bpy.context.scene.frame_set(1)
bpy.context.view_layer.update()

out_m = os.path.join(OUT_DIR, "MasterBody_M.blend")
bpy.ops.wm.save_as_mainfile(filepath=out_m)
print(f"TESTE_M_VISUAL_BAKE_OK: Acoes={len(collected)} -> {collected}")
