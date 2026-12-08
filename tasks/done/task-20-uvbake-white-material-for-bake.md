# Task 20 — UV bake: create one white material so Cycles bake has an active image (Phase A fix)

## Objective
Flow 2 now runs on the white mesh with 0 materials. Stage 2.3 fails at `bpy.ops.object.bake` with `RuntimeError: No active image found, add a material or bake to an external file`. `bake_texture` in `mesh_uv_bake.py` creates the bake image, then only assigns it by looping `for mat in mesh.materials:` — with 0 materials the loop does nothing, so there is no active image to bake into. Create one single white material for baking.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_uv_bake.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_sanitize.py`, `mesh_retopo.py`, `autofix_V01.py`, `node_blender_autofix.py`, or any workflow JSON.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then 121-236. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing.
2. In `bake_texture`, BEFORE the loop `# Assign image to a material node in all material nodes for active baking`, add this exact guard, with the same indentation as the loop:
```
        if len(mesh.materials) == 0:
            white_mat = bpy.data.materials.new(name="MAT_White")
            white_mat.use_nodes = True
            mesh.materials.append(white_mat)
```
3. Do NOT change anything else in `bake_texture`: keep the image creation (2048x2048), the colorspace, the `bpy.ops.object.bake` call with `use_selected_to_active=True`, `cage_extrusion`, `max_ray_distance`, `margin=16`, the `img.save()`, and the cleanup loop that removes the TexImage nodes. The new white material must be KEPT after baking (do NOT remove the material), so the exported OBJ/GLB has 1 material.
4. Do NOT change the seam marking, unwrap, Cycles setup, export, or report. `material_count` in the report stays as `len(mesh.materials)` — it will now be 1.
5. Do NOT add any other material, colour, or bake type.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile mesh_uv_bake.py`) returns 0 errors. Note: py_compile proves syntax only, not Blender behaviour.
- The file contains `MAT_White` exactly once, inside `bake_texture`, before the material loop.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
