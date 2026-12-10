# task-29-paint-axis-import-fix

## Objective
Fix the axis mismatch that makes flow-3 painting receive the flow-2 mesh lying down, so the front/back render catches only fragments and the paint lands in the wrong places.
Root cause (verified by Muse): flow 2 now exports the autofix OBJ Y-up (height along file Y, task-26). This script still imports with up_axis="Z" (written for the old Z-up files), so inside the paint's Blender the mesh lies down 90 degrees about X. Proof from the 22:09 paint run: stage3_02_front_back_raw.png is mostly black with scattered fragments, and the fresh albedo2k is still 76% dark (<50), mean luminance 30.6.
Fix: change the import AND both exports in this file to the flow-2 convention (forward NEGATIVE_Z, up Y). All three must change together: fixing only the import would make the exported file Z-up and break downstream.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\paint_2x_views_V01.py (ONLY this file)

## Exact Requirements
1. Read lines 1-15, 55-70, 88-100 of the allowed file (three short reads; no other file). Between reads, Start-Sleep 3 seconds.
2. Line 9: change `bpy.ops.wm.obj_import(filepath=inp, forward_axis="NEGATIVE_Y", up_axis="Z")` to `bpy.ops.wm.obj_import(filepath=inp, forward_axis="NEGATIVE_Z", up_axis="Y")`.
3. Line 63: in the `bpy.ops.wm.obj_export` call for cfg["uv_obj"], change `forward_axis="NEGATIVE_Y", up_axis="Z"` to `forward_axis="NEGATIVE_Z", up_axis="Y"`. Do not change any other argument on that line.
4. Line 96: in the `bpy.ops.wm.obj_export` call for cfg["output_obj"], change `forward_axis="NEGATIVE_Y", up_axis="Z"` to `forward_axis="NEGATIVE_Z", up_axis="Y"`. Do not change any other argument on that line.
5. Do NOT touch any other file. Do NOT touch golden_place copies, V00 files, or autorig_V01.py (the rig script has the same old axes; it is a later phase, out of scope here).
6. Validate with `py_compile` only. Do NOT run Blender, do NOT run the paint workflow, do NOT use IDE diagnostics.

## Success Criteria
- The file contains exactly three occurrences of `forward_axis="NEGATIVE_Z", up_axis="Y"` (lines 9, 63, 96) and zero occurrences of `forward_axis="NEGATIVE_Y", up_axis="Z"`.
- `py_compile` passes with no errors.
- No other line in the file changed.

## Stop Criteria
- If any of the three lines does not match the text above exactly, STOP and report the actual line content; do not guess the patch.
- If `py_compile` fails, STOP and report the error; do not fix anything else.
- On a 429/quota error, wait 30 seconds and resume from the last completed step; do not remove the pacing.
- When done, move the task file to tasks\review\ (never to done). Write the answer (what was changed, py_compile result) in the task output.
