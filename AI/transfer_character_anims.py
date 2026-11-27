import argparse
import os
import sys
import bpy

SOURCE_ANIM_DIR = r"J:\tactics-pvp\assets\models\animations"
OUTPUT_ANIM_DIR = r"J:\tactics-pvp\assets\models\animations"

ANIMATIONS = [
    "death",
    "defend",
    "dodge",
    "espadada",
    "impact",
    "jump_Down",
    "jump_up",
    "parry",
    "walk",
]

def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def find_armature(objects):
    for obj in objects:
        if obj.type == 'ARMATURE':
            return obj
    return None

def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    parser = argparse.ArgumentParser(description="Transfere animacoes FBX entre esqueletos Mixamo (Studio -> Engine).")
    parser.add_argument("--target", required=True, help="Prefixo do personagem alvo (ex: aprendiz_f)")
    parser.add_argument("--source", required=True, help="Prefixo do corpo base fonte (ex: BaseBody_F)")
    return parser.parse_args(argv)

def main():
    args = parse_args()
    base_model = os.path.join(SOURCE_ANIM_DIR, f"{args.target}_Idle.fbx")

    if not os.path.exists(base_model):
        raise FileNotFoundError(f"Modelo base nao encontrado: {base_model}")

    for anim_name in ANIMATIONS:
        src_fbx = os.path.join(SOURCE_ANIM_DIR, f"{args.source}_{anim_name}.fbx")
        out_fbx = os.path.join(OUTPUT_ANIM_DIR, f"{args.target}_{anim_name}.fbx")

        if not os.path.exists(src_fbx):
            raise FileNotFoundError(f"Arquivo de animacao nao encontrado: {src_fbx}")

        reset_scene()

        bpy.ops.import_scene.fbx(filepath=base_model)
        target_objs = list(bpy.context.scene.objects)
        target_arm = find_armature(target_objs)
        if target_arm is None:
            raise RuntimeError(f"Armature nao encontrada em {base_model}")

        if target_arm.animation_data and target_arm.animation_data.action:
            old_act = target_arm.animation_data.action
            target_arm.animation_data.action = None
            bpy.data.actions.remove(old_act)

        existing_actions = set(bpy.data.actions)

        bpy.ops.import_scene.fbx(filepath=src_fbx)
        imported_objs = [o for o in bpy.context.scene.objects if o not in target_objs]
        new_actions = [a for a in bpy.data.actions if a not in existing_actions]

        if not new_actions:
            raise RuntimeError(f"Nenhuma Action encontrada ao importar: {src_fbx}")

        anim_action = new_actions[0]
        anim_action.name = "mixamo.com"

        if target_arm.animation_data is None:
            target_arm.animation_data_create()
        target_arm.animation_data.action = anim_action
        if hasattr(target_arm.animation_data, "action_slot") and getattr(anim_action, "slots", None):
            if len(anim_action.slots) > 0:
                target_arm.animation_data.action_slot = anim_action.slots[0]

        f_start, f_end = anim_action.frame_range
        bpy.context.scene.frame_start = int(round(f_start))
        bpy.context.scene.frame_end = int(round(f_end))

        bpy.ops.object.select_all(action='DESELECT')
        for obj in imported_objs:
            obj.select_set(True)
        bpy.ops.object.delete(use_global=False)

        bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)

        bpy.ops.object.select_all(action='DESELECT')
        for obj in target_objs:
            obj.select_set(True)
        bpy.context.view_layer.objects.active = target_arm

        bpy.ops.export_scene.fbx(
            filepath=out_fbx,
            use_selection=True,
            object_types={'ARMATURE', 'MESH'},
            use_mesh_modifiers=True,
            add_leaf_bones=False,
            bake_anim=True,
            bake_anim_use_all_bones=True,
            bake_anim_use_nla_strips=False,
            bake_anim_use_all_actions=False,
            bake_anim_force_startend_keying=True,
            path_mode='COPY',
            embed_textures=True,
            axis_forward='-Z',
            axis_up='Y'
        )
        print(f"[OK] Exportado: {out_fbx} (frames {bpy.context.scene.frame_start}-{bpy.context.scene.frame_end})")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[ERRO CRITICO] {exc}", file=sys.stderr)
        sys.exit(1)



