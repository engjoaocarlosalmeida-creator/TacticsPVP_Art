# Task 21 — UV bake: break smooth ramps in the middle with a sharp + seam edge (Phase 2)

## Objective
On the final retopo mesh, smooth transitions (shoulder to arm, neck to torso,
hip to leg, wrist, hand) have no single steep edge: each edge bends only 5-15
degrees, but the bend accumulates to 60-90 degrees over several faces. The
existing 66-degree seam rule never fires on those edges, so the ramp stays
smooth, the UV unwrap has no boundary there, and P3-SAM later has no geometric
frontier to cut on. Add one sweep, after the angle-based seam marking and
before the UV unwrap, that walks each such chain, adds up the bend, and marks
the middle edge of the chain as sharp and seam.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_uv_bake.py` ONLY.

## Forbidden Files
- All other files. Do NOT touch `mesh_sanitize.py`, `mesh_retopo.py`, `autofix_V01.py`, `node_blender_autofix.py`, or any workflow JSON.

## Exact Requirements
1. Read the file once, in 2 parts only: lines 1-120, then 121-241. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after editing. Find the seam-marking block by its anchor, not by line number: the block that marks an edge as seam when the angle between its two face normals is greater than 66 degrees (verified lines 33-41 in the current 241-line file), inside `finalize_uv_bake_and_export`, while the mesh is in a `bmesh`.
2. AFTER that 66-degree seam marking and BEFORE `bm.to_mesh(mesh)` (verified line 42), add one new sweep over the same `bmesh`, using only `bmesh` and the face normals already available. Do NOT add a new import, a new file, or a new function in another file.
3. The sweep rule, exactly:
   a. Consider only edges with exactly 2 link faces, not already marked `seam`, whose dihedral angle (angle between the two face normals, in degrees) is between 5 and 66 inclusive.
   b. From such an edge, walk the face strip in one direction: move to the next face across the current edge, then pick the next edge of that face (other than the edge just crossed) that shares a vertex with it and has the largest dihedral angle in the 5-66 range. Add that angle to the running total. Stop after 8 steps, or when no next edge qualifies, or when the running total exceeds 45 degrees.
   c. If the running total exceeds 45 degrees, mark the middle edge of the walked chain (the edge at position `len(chain) // 2`) as `seam = True` and `smooth = False`. Do NOT mark any other edge of that chain.
   d. Do NOT mark an edge twice. Do NOT mark edges already marked seam by the 66-degree rule.
4. Log one line after the sweep, with `flush=True`: `[STAGE 2.3] Ramp breaks marked: {n}` where `{n}` is the number of edges marked by this sweep only.
5. Do NOT change anything else: keep the 66-degree seam rule, the UV layer rebuild, the unwrap call, `average_islands_scale`, `pack_islands`, Cycles AO/Normal bake 2048, `MAT_White` handling, final OBJ export with `forward_axis='NEGATIVE_Z', up_axis='Y'`, GLB export, and the audit files `stage3_01_mesh_locked.glb`, `stage3_02_ao_bake.png`, `stage3_02_normal_bake.png`, `stage3_03_autofix_report.json`.

## Success Criteria
- `py_compile` with the venv Python (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile mesh_uv_bake.py`) returns 0 errors. Note: py_compile proves syntax only, not Blender behaviour.
- The file contains the log string `[STAGE 2.3] Ramp breaks marked:` exactly once.
- The 66-degree seam marking is unchanged, and no unwrap, bake, export, or report logic changed.
- No other file changed.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report the error. Do NOT move the task.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
