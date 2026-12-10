# Task 25 — Diagnostic: locate where the 90-degree rotation enters (retopo) — Phase 2

## Objective
Find the exact step where the lowpoly mesh gets rotated 90 degrees about the X axis relative to highpoly_source. Do NOT edit any pipeline file. Write the answer in the task output. This is a diagnostic task only; the fix task comes after.

## Evidence (measured 08/12/2026)
- stage1_01_clean_sym.obj (retopo input): X -0.449..0.449, Y 0.000..1.350, Z -0.144..0.144 (height along +Y, correct Y-up file layout).
- stage2_03_highpoly_segmented.obj (highpoly_source export inside retopo): X -0.449..0.449, Y 0.000..1.350, Z -0.144..0.144 (same, correct).
- Lutador_F_autofix.obj (final OBJ, stage 2.3 export): X -0.449..0.449, Y -0.144..0.144, Z -1.350..-0.000 (height along -Z, rotated 90 degrees about X).
- The AO bake is 97.76% exact 0 inside the UV islands and the only lit pixels are at the feet (height 0..0.057 m), which matches a 90-degree mismatch during the bake.
- mesh_retopo.py has an [ALINHAMENTO] diagnostic after the InstantMeshes import that compares the world-space bounding boxes of retopo_obj and highpoly_source and raises on divergence over 5% of the character height. It did NOT raise in the 15:29 run, so the two meshes were aligned right after the import. The rotation must enter after that point, or the diagnostic is not measuring what it claims. Your job is to find which one.

## Allowed Files
- Read only: `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_retopo.py`, `mesh_sanitize.py`, `autofix_V01.py`, `mesh_uv_bake.py`.
- Write only (scratch, never in the pipeline folders): a driver script under `J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_retopo_test\driver_retopo_test.py`.

## Forbidden Files
- Do NOT edit any file under `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\`. Do NOT edit any workflow JSON. Do NOT touch the real audit folder `J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix\` or the Characters folder. Do NOT run ComfyUI.

## Exact Requirements
1. Read mesh_retopo.py once, in 2 parts only: lines 1-120, then lines 121 to the end of the file. Wait 8 seconds between the two reads (`Start-Sleep -Seconds 8`). Do NOT re-read after measuring. Find the import, the [ALINHAMENTO] diagnostic, and the data swap (`obj.data = retopo_mesh`) by their anchors, not by line number.
2. Write the driver script below, exactly, to `J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_retopo_test\driver_retopo_test.py`. Do NOT change its content. It imports stage1_01_clean_sym.obj, runs only the retopo function into a scratch audit folder, and prints the world bounding boxes before and after.

   Driver script (exact):
   ```
   import sys
   sys.path.insert(0, r"J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts")
   import bpy
   from mathutils import Vector

   bpy.ops.object.select_all(action="SELECT")
   bpy.ops.object.delete()
   bpy.ops.wm.obj_import(filepath=r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix\stage1_01_clean_sym.obj", forward_axis="NEGATIVE_Z", up_axis="Y")
   obj = [o for o in bpy.data.objects if o.type == "MESH"][0]

   def wbbox(o):
       ws = [o.matrix_world @ Vector(c) for c in o.bound_box]
       mn = Vector((min(p.x for p in ws), min(p.y for p in ws), min(p.z for p in ws)))
       mx = Vector((max(p.x for p in ws), max(p.y for p in ws), max(p.z for p in ws)))
       return mn, mx

   mn, mx = wbbox(obj)
   print(f"[TESTE-RETOPO] obj antes: min={mn} max={mx} extent={mx - mn}")

   import mesh_retopo
   ret = mesh_retopo.retopologize_with_native_materials(obj, r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_retopo_test")

   mn, mx = wbbox(ret["obj"])
   print(f"[TESTE-RETOPO] obj depois: min={mn} max={mx} extent={mx - mn}")
   mn, mx = wbbox(ret["highpoly_source"])
   print(f"[TESTE-RETOPO] highpoly_source depois: min={mn} max={mx} extent={mx - mn}")
   print(f"[TESTE-RETOPO] obj rotation_euler={tuple(ret['obj'].rotation_euler)} scale={tuple(ret['obj'].scale)}")
   ```
3. Run it headless only, never in the Blender GUI:
   `"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --python J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_retopo_test\driver_retopo_test.py`
   Wait for it to finish. Copy the [ALINHAMENTO] lines and the [TESTE-RETOPO] lines from its output.
4. Write the answer in the task output, with: (1) the [ALINHAMENTO] lines and the [TESTE-RETOPO] lines, copied exactly; (2) which step flips the orientation — the InstantMeshes round-trip (import), the data swap (`obj.data = retopo_mesh`), the edit-mode cleanup, or none of them (and then where); (3) whether the [ALINHAMENTO] diagnostic measured the rotation or missed it, and why; (4) the exact fix location (file and lines) for the next task. Do NOT edit any pipeline file. Validate nothing with py_compile, this task is diagnostic only.

## Stop Criteria
- Stop after the answer is written. Do NOT run ComfyUI, do NOT open the Blender GUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If the Blender run fails, stop and report the error exactly as printed. Do NOT retry with different settings.
- If a 429 quota error occurs, wait 30 seconds and resume the same task from the last completed step. Do NOT restart the task.
