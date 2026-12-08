# Task 22 — UV bake: replace ANGLE_BASED unwrap with Smart Project (Phase 2)

## Objective
The current UV is almost empty: measured on the real `Lutador_F_autofix.obj`
(08/12/2026, Muse via SSH/Blender), UV area is 0.0081 of 1.0, AO bake is
99.9% black and the normal bake is flat blue. Diagnosis, measured, not guessed:
`ANGLE_BASED` unwrap with only 458 seams over 66 degrees (of 71,697 edges)
cannot unfold a closed 35,847-quad human mesh — in a Blender re-run it
collapsed to a thin strip (UV x max 0.013, area 0.0041). The same mesh, same
seams, same `average_islands_scale` + `pack_islands`, with Smart Project
instead, gives UV area 0.4948, 148 islands, largest island 7,237 faces.
Replace the one unwrap call with Smart Project. Nothing else changes.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_uv_bake.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_sanitize.py`, `mesh_retopo.py`, `autofix_V01.py`, `node_blender_autofix.py`, or any workflow JSON. Do NOT change the seam marking, the ramp-break sweep from task-21, the bake, the export, or the report.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then lines 121 to the end of the file. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing. Find the unwrap call by its exact anchor, not by line number: `bpy.ops.uv.unwrap(method="ANGLE_BASED", margin=0.015)` (verified line 56 before task-21; task-21 may have added lines above it, so use the anchor text, never the line number).
2. Replace ONLY that one line with exactly this line:
   `bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.015)`
   Keep the two lines after it unchanged: `bpy.ops.uv.average_islands_scale()` and `bpy.ops.uv.pack_islands(margin=0.012, rotate=True)`.
3. Update ONLY the comment directly above the unwrap call (verified line 53) to say the unwrap is Smart Project, angle-limited, instead of "along marked material seams". Do NOT change any other comment.
4. Do NOT change anything else: keep the 66-degree seam marking, the task-21 ramp-break sweep and its log line `[STAGE 2.3] Ramp breaks marked:`, the UV layer rebuild, `average_islands_scale`, `pack_islands`, Cycles AO/Normal bake 2048, `MAT_White` handling, final OBJ export with `forward_axis='NEGATIVE_Z', up_axis='Y'`, GLB export, and the audit files `stage3_01_mesh_locked.glb`, `stage3_02_ao_bake.png`, `stage3_02_normal_bake.png`, `stage3_03_autofix_report.json`.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile mesh_uv_bake.py`) returns 0 errors. Note: py_compile proves syntax only, not Blender behaviour.
- The file contains `bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.015)` exactly once.
- The file contains NO `bpy.ops.uv.unwrap(method="ANGLE_BASED"` anymore.
- The task-21 ramp-break log string `[STAGE 2.3] Ramp breaks marked:` is still present exactly once.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
