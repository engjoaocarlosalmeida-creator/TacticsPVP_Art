# Task 24 — UV bake: save fresh AO and normal copies next to the OBJ (Phase 2)

## Objective
Flow 3 painting looks for the AO bake next to the mesh, as `<obj_stem>_ao_bake.png` (see paint_2x_blender.py line 227: `ao_bake_path = os.path.splitext(active_mesh)[0] + "_ao_bake.png"`). The bake in mesh_uv_bake.py only saves the AO and normal PNGs in the audit folder, so the files next to the OBJ go stale and painting uses an old AO. After the bakes, also save fresh copies next to the OBJ with the names flow 3 expects. Nothing else changes.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_uv_bake.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_sanitize.py`, `mesh_retopo.py`, `autofix_V01.py`, `node_blender_autofix.py`, `paint_2x_blender.py`, or any workflow JSON. Do NOT change the seam marking, the ramp-break sweep, the Smart Project unwrap, the bake settings, the export, or the report.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then lines 121 to the end of the file. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing. Find the audit-copy block by its anchor, not by line number: the block that copies `ao_path` to `stage3_02_ao_bake.png` and `normal_path` to `stage3_02_normal_bake.png` inside `finalize_uv_bake_and_export`, after both bakes.
2. Apply ONLY this exact replacement. If the old snippet does not match exactly, stop and report it. Do NOT improvise a different fix.

   Old snippet (exact):
   ```
    if audit_dir:
        import shutil
        shutil.copy(ao_path, os.path.join(audit_dir, "stage3_02_ao_bake.png"))
        shutil.copy(normal_path, os.path.join(audit_dir, "stage3_02_normal_bake.png"))
   ```
   New snippet (exact):
   ```
    import shutil
    if audit_dir:
        shutil.copy(ao_path, os.path.join(audit_dir, "stage3_02_ao_bake.png"))
        shutil.copy(normal_path, os.path.join(audit_dir, "stage3_02_normal_bake.png"))
    obj_dir = os.path.dirname(output_obj)
    obj_stem = os.path.splitext(os.path.basename(output_obj))[0]
    shutil.copy(ao_path, os.path.join(obj_dir, f"{obj_stem}_ao_bake.png"))
    shutil.copy(normal_path, os.path.join(obj_dir, f"{obj_stem}_normal_bake.png"))
   ```
   What this does: after the audit copies, it also saves the fresh AO and normal next to the OBJ with the exact names flow 3 painting expects.
3. Do NOT change anything else: keep the 66-degree seam rule, the ramp-break sweep and its log line, the Smart Project unwrap, `average_islands_scale`, `pack_islands`, Cycles AO/Normal bake 2048, `MAT_White` handling, final OBJ export with `forward_axis='NEGATIVE_Z', up_axis='Y'`, GLB export, and the audit files.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile mesh_uv_bake.py`) returns 0 errors. Note: py_compile proves syntax only, not Blender behaviour.
- The file contains `f"{obj_stem}_ao_bake.png"` exactly once.
- The file contains `f"{obj_stem}_normal_bake.png"` exactly once.
- The file still contains the `stage3_02_ao_bake.png` and `stage3_02_normal_bake.png` copies.
- The file contains the log string `[STAGE 2.3] Ramp breaks marked:` exactly once.
- The file contains `bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.015)` exactly once and NO `bpy.ops.uv.unwrap(method="ANGLE_BASED"` anymore.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
