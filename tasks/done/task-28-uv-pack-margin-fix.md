# Task 28 — Reduce UV pack margins to recover coverage

## Objective
Recover UV coverage on Lutador_F by reducing the two pack margins in the UV block of mesh_uv_bake.py from 0.015 / 0.012 to 0.003. Nothing else changes.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_uv_bake.py`

## Exact Requirements
1. Read lines 100-120 of mesh_uv_bake.py only. Do not read any other lines of this file. Do not read any other file.
2. Apply exactly these two changes, nothing else:
   - Line 111, old:
     `    bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.015)`
     new:
     `    bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.003)`
   - Line 113, old:
     `    bpy.ops.uv.pack_islands(margin=0.012, rotate=True)`
     new:
     `    bpy.ops.uv.pack_islands(margin=0.003, rotate=True)`
3. Do NOT change `angle_limit=66.0`, `average_islands_scale()`, `rotate=True`, or any other line. Do NOT change the ramp-break sweep, the 66-degree seam marking, the bake settings, or the export settings.
4. Validate with py_compile only:
   `python -m py_compile mesh_uv_bake.py`
   py_compile proves syntax only.
5. Write the answer in the task output: the two old values, the two new values, and the py_compile result.

## Success Criteria
- Line 111 reads `bpy.ops.uv.smart_project(angle_limit=66.0, island_margin=0.003)`.
- Line 113 reads `bpy.ops.uv.pack_islands(margin=0.003, rotate=True)`.
- No other line of the file changed.
- py_compile passes.

## Stop Criteria
- Stop after the answer is written. Do NOT run Blender, do NOT run ComfyUI, do NOT run the flow, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to done.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
