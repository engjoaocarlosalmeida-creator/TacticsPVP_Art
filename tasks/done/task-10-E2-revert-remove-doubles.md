=== TASK (FIX, E2-REVERT): Revert merge_by_distance to remove_doubles in Blender 5.2 ===

Objective: fix the Stage 2.1 crash only. Tested in Blender 5.2.3 LTS: `bpy.ops.mesh.merge_by_distance` raises `AttributeError: could not be found`, while `bpy.ops.mesh.remove_doubles` returns `FINISHED`. The E2 rename was wrong for Blender 5.2.

Allowed files:
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_sanitize.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_retopo.py`

Read plan: read `mesh_sanitize.py` lines 110 to 130, read `mesh_retopo.py` lines 120 to 140. Do not read other ranges. Pause `Start-Sleep -Seconds 3` between the two reads only. Do not pause after edits or validation.

Exact requirement: in `mesh_sanitize.py` line 120 replace `bpy.ops.mesh.merge_by_distance(threshold=0.0001)` with `bpy.ops.mesh.remove_doubles(threshold=0.0001)`. In `mesh_retopo.py` line 131 replace `bpy.ops.mesh.merge_by_distance(threshold=0.00035)` with `bpy.ops.mesh.remove_doubles(threshold=0.00035)`. Do not change thresholds. Do not change any other line.

Anti-stop: run in one continuous run, resume automatically from the last completed step, if 429 wait 30s and resume. Validate only with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe` on both files, 0 errors = finish. Do not wait for IDE diagnostics.
=== TASK END ===
