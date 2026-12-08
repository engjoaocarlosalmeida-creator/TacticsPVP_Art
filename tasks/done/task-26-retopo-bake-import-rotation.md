# Task 26 — Retopo: bake the OBJ import rotation into the retopo mesh (Phase 2)

## Objective
Fix the 90-degree orientation mismatch that makes the Stage 2.3 AO and normal bakes miss. Root cause, measured 08/12/2026: `bpy.ops.wm.obj_import` stores the mesh in file coordinates (height along local Y) and puts the axis conversion in the object rotation (+90 deg about X). The retopo round-trip therefore returns a mesh whose local data lies along Y. The data swap `obj.data = retopo_mesh` moves that lying data into `obj`, which has rotation 0 (sanitize baked it), so the lowpoly ends up lying in world space, 90 deg from `highpoly_source`, and the bake rays miss everywhere except the feet. Baking the import rotation into the retopo mesh data before the swap makes its local data upright, matching `highpoly_source`. Nothing else changes.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_retopo.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_sanitize.py`, `mesh_uv_bake.py`, `autofix_V01.py`, `node_blender_autofix.py`, `paint_2x_blender.py`, or any workflow JSON. Do NOT change the InstantMeshes call, the [ALINHAMENTO] diagnostic, the data swap, the edit-mode cleanup, the material clearing, or the bmesh stats.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then lines 121 to the end of the file. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing. Find the anchor by its text, not by line number: the two lines that assign `retopo_obj` from the active object and rename it to `"TacticsRetopoMesh"`, right after the `bpy.ops.object.join()` block and right before the [ALINHAMENTO] diagnostic. The file uses TAB indentation; keep the tabs exactly.
2. Apply ONLY this exact replacement, directly after those two lines. If the old snippet does not match exactly, stop and report it. Do NOT improvise a different fix.

   Old snippet (exact, TAB indentation):
   ```
   	retopo_obj = cast(bpy.types.Object, bpy.context.active_object)
   	retopo_obj.name = "TacticsRetopoMesh"
   ```
   New snippet (exact, TAB indentation):
   ```
   	retopo_obj = cast(bpy.types.Object, bpy.context.active_object)
   	retopo_obj.name = "TacticsRetopoMesh"

   	# Bake the OBJ import rotation into the mesh data. wm.obj_import stores
   	# the mesh in file coordinates and puts the axis conversion in the object
   	# rotation (+90 deg about X). Without this, obj.data = retopo_mesh below
   	# moves lying data into obj (rotation 0), so the mesh ends up lying in
   	# world space, 90 deg from highpoly_source, and the bake rays miss.
   	bpy.ops.object.select_all(action="DESELECT")
   	retopo_obj.select_set(True)
   	bpy.context.view_layer.objects.active = retopo_obj
   	bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
   ```
   What this does: it bakes retopo_obj's +90-degree X rotation into its vertices (lying data becomes upright) and resets its rotation to 0, so the data swap below moves upright data into obj and the mesh stays upright in world space, aligned with highpoly_source.
3. Do NOT change anything else: keep the highpoly export, the tmp_in export, the InstantMeshes call, the tmp_out import, the join, the [ALINHAMENTO] diagnostic exactly as it is, the data swap, the temp-file cleanup, the edit-mode cleanup, the material clearing, and the bmesh stats.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile mesh_retopo.py`) returns 0 errors. Note: py_compile proves syntax only, not Blender behaviour.
- The file contains `bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)` exactly once.
- The file still contains the `[ALINHAMENTO - mesh_retopo]` diagnostic lines and the `obj.data = retopo_mesh` swap.
- The file still contains `bpy.ops.wm.obj_import(filepath=tmp_out_obj, forward_axis="NEGATIVE_Z", up_axis="Y")` exactly once.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
