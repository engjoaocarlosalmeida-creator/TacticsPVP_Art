# Task 14 — AutoFix: remove material metadata (Phase A, reorder pipeline)

## Objective
Make `TacticsBlenderAutoFix` work on the white (untextured) mesh only. Remove the stage0 material-metadata input. The material step moves to after Flow 3 painting.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_blender_autofix.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_sanitize.py`, `mesh_retopo.py`, `mesh_uv_bake.py`, `autofix_V01.py`, `node_mesh_material_baker.py`, any workflow JSON.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then 121-154. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing.
2. Remove the `raw_materials_json` / `material_metadata` loading block (lines ~67-79). Do NOT load, parse, or warn about `{character}_raw_materials.json` anymore.
3. Remove `"material_metadata": material_metadata` from the `cfg` dict.
4. Change the error message in `run_autofix` from "Malha pintada nao encontrada" to "Malha nao encontrada". Keep the rest of the message.
5. Keep everything else unchanged: timeout 600, line-by-line streaming with `flush=True`, audit cleanup of `stage1_` to `stage4_`, `raw_obj_override` input (now the white mesh), `merge_distance`, `smooth_iterations`, `target_height_m`, `gender`, `character_name`.
6. Do NOT add any new input, output, or material logic.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile node_blender_autofix.py`) returns 0 errors.
- No occurrence of `material_metadata` or `raw_materials_json` remains in the file.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume from the last completed step. Do NOT restart the task.
