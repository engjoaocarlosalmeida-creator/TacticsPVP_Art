# Task 33: Stop the material baker from overwriting the flow-2 raw mesh files (write _segmented outputs)

## Prerequisite

Do not run this task before the flow-3 paint rerun has finished: task-29 (paint-axis fix) must be done, and a fresh paint rerun must have produced a correct `Lutador_F_autofix_albedo2k.png` and `Lutador_F_autofix_painted2x.obj` in `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\`. The edit itself does not depend on the paint files, but the result is only exercised against the fresh painted mesh. Run this task after task-32.

## Objective

Stop `TacticsMeshMaterialBaker` from overwriting the flow-2 raw mesh files. Today `bake_native_materials` writes the segmented mesh to `{c_name}_raw.obj`, `{c_name}_raw.mtl` and `{c_name}_raw_materials.json` in the character folder. Those are the same filenames as the Hunyuan raw mesh (`Lutador_F_raw.obj`, 10.3 MB), which is also the default input of the AutoFix node (`node_blender_autofix.py` line 17). Running the baker destroys the raw input, and a flow-2 rerun overwrites the baker's output (exactly what happened on 08/12/2026: the 06:57 baker output was replaced by the 21:37 flow-2 `raw.obj`). The segmented mesh must be written to `{c_name}_segmented.*` instead.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_mesh_material_baker.py` (only this file)

## Exact Requirements

Read plan (smallest reads that cover the edits, maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1-60 lines when another large read follows; no pacing before or after the final edit and validation):

1. Read lines 100-106 (the output path assignments).
2. Read lines 118-122 (the `mtllib` line in the OBJ writer).
3. Read lines 156-173 (the stage0_02 copy, the `mtllib` fix, and the return).

Requirements:

1. On lines 103-105, replace exactly these old lines:
   ```
           raw_obj_path = os.path.join(char_dir, f"{c_name}_raw.obj")
           raw_mtl_path = os.path.join(char_dir, f"{c_name}_raw.mtl")
           meta_json_path = os.path.join(char_dir, f"{c_name}_raw_materials.json")
   ```
   with exactly these new lines (keep the variable names `raw_obj_path`, `raw_mtl_path`, `meta_json_path` unchanged; only the filename strings change):
   ```
           raw_obj_path = os.path.join(char_dir, f"{c_name}_segmented.obj")
           raw_mtl_path = os.path.join(char_dir, f"{c_name}_segmented.mtl")
           meta_json_path = os.path.join(char_dir, f"{c_name}_segmented_materials.json")
   ```
2. On line 121, replace exactly this old line:
   `            f_obj.write(f"mtllib {c_name}_raw.mtl\n")`
   with exactly this new line:
   `            f_obj.write(f"mtllib {c_name}_segmented.mtl\n")`
3. On line 166, replace exactly this old line:
   `        obj_content = obj_content.replace(f"mtllib {c_name}_raw.mtl", "mtllib stage0_02_materials_resolved.mtl")`
   with exactly this new line:
   `        obj_content = obj_content.replace(f"mtllib {c_name}_segmented.mtl", "mtllib stage0_02_materials_resolved.mtl")`
4. Do NOT change the metadata payload keys, the stage0_02/stage0_03 filenames, the audit dir, or the return statement on line 173 (it returns `raw_obj_path`, which now points at the segmented OBJ).
5. Append a short RESULT section at the end of this task file stating the lines changed and the `py_compile` result.

## Success Criteria

- `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_mesh_material_baker.py` passes (py_compile proves syntax only, not correctness).
- The strings `{c_name}_raw.obj`, `{c_name}_raw.mtl` and `{c_name}_raw_materials.json` no longer appear as output filenames in lines 103-105, 121 and 166.
- The file contains `{c_name}_segmented.obj`, `{c_name}_segmented.mtl` and `{c_name}_segmented_materials.json`.
- No other line in the file is changed.

## Stop Criteria

- If `py_compile` fails, stop. Do not run the baker, ComfyUI, or Blender. Do not edit any other file.
- On a 429 quota error, wait 30 seconds (or the retry delay if one is given) and resume from the last completed step after checking the disk.
- After validation passes, move this task file to `tasks\review\`. Never move it to `tasks\done\`.

## RESULT

- Lines changed: renamed the baker OBJ, MTL, and JSON outputs to `{c_name}_segmented.*`, including the `mtllib` reference.
- `py_compile`: passed with no errors.
