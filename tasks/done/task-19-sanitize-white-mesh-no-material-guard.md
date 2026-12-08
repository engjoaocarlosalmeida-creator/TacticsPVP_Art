# Task 19 — Sanitize: allow white mesh with 0 materials (Phase A fix)

## Objective
Flow 2 now runs on the white (untextured) mesh, which has 0 materials. `mesh_sanitize.py` still raises an error when the mesh has fewer than 2 materials, so Stage 2.1 fails before any work. Remove that guard only.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_sanitize.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_retopo.py`, `mesh_uv_bake.py`, `autofix_V01.py`, `node_blender_autofix.py`, or any workflow JSON.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then 121-238. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing.
2. Remove ONLY the material guard at lines 49-51:
```
	# Validate incoming materials
	if len(mesh_data.materials) < 2:
		raise RuntimeError(f"[ERRO DE MATERIAIS - mesh_sanitize] A malha importada possui menos de 2 materiais ({len(mesh_data.materials)} encontrados). O pipeline nativo exige separacao de materiais.")
```
3. Replace it with one line, with the same indentation:
```
	# White mesh: 0 materials is valid. Material is defined after Flow 3 painting, not here.
```
4. Do NOT change anything else. In particular, do NOT change the Principled BSDF loop (it is already safe on an empty material list), the voxel-remesh material transfer (it already does nothing when the reference has 0 materials), `remove_doubles`, the scale to `target_height_m`, or the `stage1_01_clean_sym.obj` export.
5. Log one line after import, with `flush=True`, if not already present: `[STAGE 2.1] Sanitize started, white mesh, {len(mesh_data.materials)} materials`. Do NOT add any other print.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile mesh_sanitize.py`) returns 0 errors. Note: py_compile proves syntax only, not Blender behaviour.
- No occurrence of `ERRO DE MATERIAIS` or `menos de 2 materiais` remains in the file.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
