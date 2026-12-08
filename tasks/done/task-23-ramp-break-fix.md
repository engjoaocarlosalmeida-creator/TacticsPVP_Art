# Task 23 — UV bake: fix the ramp-break sweep so it can mark an edge (Phase 2)

## Objective
Task 21 added a sweep that walks face strips, adds up dihedral angles, and marks the middle edge when the total passes 45 degrees. The sweep as applied never marks anything: it stops the walk BEFORE the total passes 45 degrees, so the total can never pass 45 degrees, and the marking condition after the walk can never be true. It also requires the chain to have at least 3 edges, which task 21 never asked for. Fix only the marking logic of that sweep, with an exact patch. Nothing else changes.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_uv_bake.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_sanitize.py`, `mesh_retopo.py`, `autofix_V01.py`, `node_blender_autofix.py`, or any workflow JSON. Do NOT change the 66-degree seam marking, the Smart Project unwrap, the bake, the export, or the report.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then lines 121 to the end of the file. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing. Find the ramp-break sweep by its anchor, not by line number: the block that starts with the comment `# Sweep to break smooth ramps in the middle with a sharp + seam edge`, inside `finalize_uv_bake_and_export`, while the mesh is in a `bmesh`.
2. Apply ONLY these two exact replacements. If an old snippet does not match exactly, stop and report it. Do NOT improvise a different fix.

   Replacement A — inside the walk loop. Old snippet (exact):
   ```
                if accum_angle + e_angle > max_accum_angle + math.radians(1e-5):
                    break
                chain.append(next_e)
                accum_angle += e_angle
                curr_edge = next_e
                curr_face = next_face
   ```
   New snippet (exact):
   ```
                chain.append(next_e)
                accum_angle += e_angle
                curr_edge = next_e
                curr_face = next_face
                if accum_angle > max_accum_angle:
                    break
   ```
   What this does: add the next edge angle to the running total first, then stop the walk when the total passes 45 degrees.

   Replacement B — after the walk loop. Old snippet (exact):
   ```
            if accum_angle > max_accum_angle and len(chain) >= 3:
   ```
   New snippet (exact):
   ```
            if accum_angle > max_accum_angle:
   ```
   What this does: mark the middle edge when the total passes 45 degrees, with no minimum chain length.

   Do NOT change anything else in the sweep: keep the candidate selection, the 8-step limit, the 5-to-66-degree range, the middle-edge rule (`chain[len(chain) // 2]`), the `seam = True` and `smooth = False` marking, the `ramp_marked` count, and the log line.
3. Do NOT change anything else: keep the 66-degree seam rule, the UV layer rebuild, `bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.015)`, `average_islands_scale`, `pack_islands`, Cycles AO/Normal bake 2048, `MAT_White` handling, final OBJ export with `forward_axis='NEGATIVE_Z', up_axis='Y'`, GLB export, and the audit files `stage3_01_mesh_locked.glb`, `stage3_02_ao_bake.png`, `stage3_02_normal_bake.png`, `stage3_03_autofix_report.json`.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile mesh_uv_bake.py`) returns 0 errors. Note: py_compile proves syntax only, not Blender behaviour.
- The file contains `if accum_angle > max_accum_angle:` exactly twice.
- The file contains NO `accum_angle + e_angle > max_accum_angle` anymore.
- The file contains NO `len(chain) >= 3` anymore.
- The file contains the log string `[STAGE 2.3] Ramp breaks marked:` exactly once.
- The file contains `bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.015)` exactly once and NO `bpy.ops.uv.unwrap(method="ANGLE_BASED"` anymore.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
