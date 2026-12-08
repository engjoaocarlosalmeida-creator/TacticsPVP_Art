# Task 16 — UV bake: seams by angle, not by material (Phase A)

## Objective
`mesh_uv_bake.py` currently marks seams on edges between materials and creates `MAT_01_...` vertex groups. The input is now a white mesh with no materials. Seams must come from geometry angle, not material borders.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_uv_bake.py` ONLY.

## Forbidden Files
- All other files.

## Exact Requirements
1. Read the file once, in 3 parts only: lines 1-120, 121-240, 241-287. Wait 8 seconds between reads (`Start-Sleep -Seconds 8`) only if another large read follows. Do NOT re-read after editing.
2. Remove the material-border seam marking (edges between different materials). Replace it with angle-based seam marking: mark an edge as seam when the angle between its two face normals is greater than 66 degrees.
3. Remove the `MAT_...` vertex-group creation for materials. Keep `GRP_WAIST` / `GRP_LEGS` groups only if they do not depend on materials; otherwise remove them and note it in the summary.
4. Keep: `unwrap(method="ANGLE_BASED", margin=0.015)`, `average_islands_scale`, `pack_islands`, Cycles AO/Normal bake 2048, final OBJ export with `forward_axis='NEGATIVE_Z', up_axis='Y'`, audit files `stage3_01_mesh_locked.glb`, `stage3_02_ao_bake.png`, `stage3_02_normal_bake.png`, `stage3_03_autofix_report.json`.
5. Log one line: `[STAGE 2.3] UV done, seams by angle, no material groups`, with `flush=True`.

## Success Criteria
- `py_compile` with the venv Python returns 0 errors.
- No `MAT_` vertex-group creation from materials remains.
- UV unwrap, bake, and export logic otherwise unchanged.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report. If a 429 occurs, wait 30 seconds and resume from the last completed step.
