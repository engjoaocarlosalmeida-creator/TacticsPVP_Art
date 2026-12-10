# Task 32: Stop the material baker from deleting the flow-2 audit folder (use _audit_materials)

## Prerequisite

Do not run this task before the flow-3 paint rerun has finished: task-29 (paint-axis fix) must be done, and a fresh paint rerun must have produced a correct `Lutador_F_autofix_albedo2k.png` and `Lutador_F_autofix_painted2x.obj` in `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\`. The edit itself does not depend on the paint files, but the result is only exercised against the fresh painted mesh.

## Objective

Stop `TacticsMeshMaterialBaker` from deleting the flow-2 audit folder. Today `bake_native_materials` starts with `shutil.rmtree` on `J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix`, which holds the flow-2 audit artifacts (`stage3_01_mesh_locked.glb`, `stage2_03_highpoly_segmented.obj`, `stage3_02_ao_bake.png`, `stage3_02_normal_bake.png`). Running the baker after flow 2 destroys that audit trail. The baker must write its own stage0 audit files to a dedicated folder instead.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_mesh_material_baker.py` (only this file)

## Exact Requirements

Read plan (smallest read that covers the edit, maximum 120 lines per read):

1. Read lines 23-28 (the `audit_dir` assignment and the `rmtree`/`makedirs` lines).

Requirement:

1. On line 25, replace exactly this old line:
   `        audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix"`
   with exactly this new line:
   `        audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_materials"`
2. Keep lines 26-27 (`shutil.rmtree(audit_dir, ignore_errors=True)` and `os.makedirs(audit_dir, exist_ok=True)`) unchanged; they now operate on the new folder.
3. Do NOT change any stage0 filename (`stage0_01_clusters_raw`, `stage0_02_materials_resolved`, `stage0_03_materials_report`), the MTL/OBJ writing, or the return values.
4. Append a short RESULT section at the end of this task file stating the lines changed and the `py_compile` result.

## Success Criteria

- `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_mesh_material_baker.py` passes (py_compile proves syntax only, not correctness).
- The string `_audit_autofix` no longer appears anywhere in the file.
- The string `_audit_materials` appears exactly once (line 25).
- No other line in the file is changed.

## Stop Criteria

- If `py_compile` fails, stop. Do not run the baker, ComfyUI, or Blender. Do not edit any other file.
- On a 429 quota error, wait 30 seconds (or the retry delay if one is given) and resume from the last completed step after checking the disk.
- After validation passes, move this task file to `tasks\review\`. Never move it to `tasks\done\`.

## RESULT

- Lines changed: changed `audit_dir` from `_audit_autofix` to `_audit_materials`.
- `py_compile`: passed with no errors.
