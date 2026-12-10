# Task 42 — Stage 6: export the painted mesh and report (`paint/stage6_export.py`)

## Objective

Extract step 3.6 (export the painted OBJ and mesh pack, write the paint report) from `paint_from_2x_views` into a new module `paint/stage6_export.py`, rewire workflow 03 so the six stage nodes replace node 1, and remove node 1. The old path stops being used only after stage 6 works. Prerequisite: task-41 done. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage6_export.py` (create)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (append one class)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\__init__.py` (register the new node only)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py` (delegate step 3.6 only; delete `paint_from_2x_views` only after the new path is validated — see step 5)
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json` (add node 12, rewire nodes 2 and 3 to node 12, remove node 1)

Do not edit any other file. This task moves step 3.6 only. Do not move code that belongs to another step.

## Exact Requirements

Indentation: `paint_2x_blender.py` and the new `paint/stage6_export.py` use one tab per indent level. `node_paint_stages.py` and `__init__.py` use 4 spaces per indent level. Match the existing indentation exactly in every patch.

Line numbers below are as read before task-35; earlier tasks may have shifted them. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given lines, search for the exact snippet; if the snippet differs, STOP and report.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 215–220 (6 lines, stem and temp files)
   - `paint_2x_blender.py` lines 640–676 (37 lines, idmap end, step 3.6, finally)
   - `node_paint_2x.py` lines 45–85 (41 lines, `run_paint` and the class footer)
   - `node_paint_2x.py` line 86 (1 line, display name)
2. Create `paint/stage6_export.py` with the function `export_painted(active_mesh, character_name, character_dir, atlas_final_png, idmap_png, audit_dir, blender_exe, paint_script)` that does current lines 654–670, with the new report file added:
   - Print `[3.6] Exporting painted2x.obj & mesh_pack.zip` (line 654).
   - Build the cfg dict exactly as line 655 (`{"input_mesh": active_mesh, "texture_png": atlas_final_png, "output_obj": out_obj, "apply_texture": True, "ao_bake_path": ""}`), where `out_obj` uses the `_paint` stem (task-35): `out_obj = os.path.join(character_dir, character_name + "_paint_2x.obj")`.
   - Write the cfg to `paint_cfg.json` in the audit dir (line 655), run Blender with the same arguments as line 656, check the return code exactly as lines 657–659.
   - Write the `.mtl` file exactly as lines 660–663 (material `MAT_White`, `map_Kd` and `map_Ke` pointing to the albedo PNG name).
   - Build the zip exactly as lines 665–668 (`{character_name}_paint_mesh_pack.zip` containing `out_obj`, `out_mtl`, the albedo PNG and `idmap_png`).
   - NEW: write the paint report as `<character_dir>/<character_name>_paint_report.txt` (fixed name, overwrite each run) with these lines: `Character: <character_name>`, `Painted OBJ: <out_obj>`, `Albedo: <tex_png>`, `ID Map: <idmap_png>`, `Mesh pack: <out_zip>`, `Atlas final: <atlas_final_png>`, `AO used: <ao_used_png or "none">`. The function receives `ao_used_png` as an extra parameter (pass it as `None` when absent).
   - Return a tuple `(out_obj, report_text)` where `report_text` is the exact text written to the report file.
   Imports in the new module: `os, json, shutil, subprocess, zipfile`. The stage module must NOT import anything from `paint_2x_blender.py` or from the package. The function does NOT create the character folder.
3. In `paint_2x_blender.py`: replace lines 654–670 with:
	```
	out_obj, rep = export_painted(active_mesh, character_name, character_dir, atlas_final_png, idmap_png, audit_dir, BLENDER_EXE, PAINT_SCRIPT, ao_used_png)
	```
	and add `from .paint.stage6_export import export_painted` after the existing imports. (`atlas_final_png`, `idmap_png` and `ao_used_png` are the variables from the task-41 delegation.) The function keeps returning `(out_obj, rep)` exactly as before.
4. Append class `TacticsPaintStage6Export` to `node_paint_stages.py`:
   - `INPUT_TYPES` required: `atlas_final_png` (`"STRING"`, `{"default": ""}`), `idmap_png` (`"STRING"`, `{"default": ""}`), `clean_obj_path` (COMBO, same `_scan_clean_objs()` as node 1 — import it with `from .node_paint_2x import _scan_clean_objs`).
   - `RETURN_TYPES = ("STRING", "MESH", "STRING")`; `RETURN_NAMES = ("painted_obj_path", "preview_mesh", "paint_report")`; `FUNCTION = "run_stage6"`; `CATEGORY = "TacticsPVP/3D Pipeline"`.
   - `run_stage6`: derive `character_name`, `character_dir` and `active_mesh` exactly as `paint_from_2x_views` lines 184–195; call `export_painted(active_mesh, character_name, character_dir, atlas_final_png, idmap_png, audit_dir, BLENDER_EXE, PAINT_SCRIPT, ao_used_png)` with `ao_used_png = os.path.join(character_dir, character_name + "_paint_ao_used.png") if os.path.exists(...) else None` and `audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_paint"`; then load the painted OBJ with trimesh and build the preview mesh exactly as `run_paint` lines 70–82 (same vertex/normal/UV handling with Y inverted, same texture load from `tex_png`, same fallback when the albedo is missing).
   - Register in `__init__.py` the same way as stages 1–5: import the class, add it to `NODE_CLASS_MAPPINGS`, and add `"TacticsPaintStage6Export": "6. Exportar Pintura",` to `NODE_DISPLAY_NAME_MAPPINGS`.
5. Validate the new path before removing the old one: run `py_compile` on `paint/stage6_export.py`, `node_paint_stages.py` and `paint_2x_blender.py`. Only if all three pass, delete `paint_from_2x_views` (lines 182–676) and its now-unused imports from `paint_2x_blender.py`. Keep `node_paint_2x.py` (the old node 1 class) on disk for this task — it is removed in a later cleanup task; only the workflow is rewired here.
6. Workflow 03 JSON: add node id 12, type `TacticsPaintStage6Export`, title `6. Exportar Pintura`, pos `[2580, 450]`, size `[440, 170]`; rewire: delete links 1, 2 and 3 (node 1 to nodes 2 and 3); add links (new link ids 13–17): stage-5 output 0 (`atlas_final_png`) to stage-6 input `atlas_final_png` (13); stage-5 output 1 (`idmap_png`) to stage-6 input `idmap_png` (14); stage-6 output 0 (STRING) to node 2 input 0 (15); stage-6 output 1 (MESH) to node 3 input 0 (16); stage-6 output 2 (STRING) to node 2 input 1 (17). Update node 2's `arquivo_existente` widget to the `_paint` stem path (`...\Lutador_F_paint_2x.obj`); update node 3's prefix to `3d/Lutador_F_paint_2x`. Delete node 1 entirely. Set `last_node_id` to 12 and `last_link_id` to 17. Validate the JSON by loading it with python's `json` module (parse only, run nothing). Do NOT change nodes 2 and 3 in any other way.
7. Do NOT: change the Blender export call, change the `.mtl` content, change the zip contents, change the report lines, run Blender, ComfyUI, or the workflow.
8. Validate the three `.py` files (`paint/stage6_export.py`, `node_paint_stages.py`, `paint_2x_blender.py`) with `py_compile` only. `py_compile` proves syntax only. Validate the workflow JSON by parsing it.
9. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what moved, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on all three `.py` files.
- The workflow 03 JSON parses; node 12 exists with the right type, title, position, and five links (two from stage 5, three to nodes 2 and 3); node 1 is gone; nodes 2 and 3 point at the `_paint` stem.
- `paint_from_2x_views` is gone from `paint_2x_blender.py`; the six stage modules contain all of its behavior.
- The report file is written with the exact name `<character_name>_paint_report.txt` in the character folder.

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If `py_compile` fails, stop and do NOT delete `paint_from_2x_views` or rewire the workflow.
- If the workflow JSON does not parse, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Created `paint/stage6_export.py` with `export_painted`, including `_paint_2x.obj`, `.mtl`, `_paint_mesh_pack.zip`, and `_paint_report.txt` outputs.
- Appended `TacticsPaintStage6Export` to `node_paint_stages.py` and registered it in `__init__.py`, including the painted mesh preview.
- Delegated step 3.6 and removed `paint_from_2x_views` from `paint_2x_blender.py`; retained only the Blender executable/constants needed by stage nodes.
- Rewired workflow 03 to node 12, removed node 1 and old links 1–3, added links 13–17, updated nodes 2 and 3 to the `_paint` stem, and set `last_node_id=12` and `last_link_id=17`.
- `py_compile` output: no errors for `paint/stage6_export.py`, `node_paint_stages.py`, and `paint_2x_blender.py`.
- Workflow 03 JSON parsed successfully; node 12, node 1 removal, and links 13–17 passed read-only verification.


## REVIEW (Muse, 09/12/2026) — FAILED, one error

The task is NOT approved. Do NOT redo the whole task. Fix only this one error, in `paint/stage6_export.py` only, then move this task back to `tasks\review\`.

Error: the log line says `[3.6] Exporting painted2x.obj & mesh_pack.zip...`, but task-35 renamed the outputs to `paint_2x.obj` and `paint_mesh_pack.zip`. Change the print to `[3.6] Exporting paint_2x.obj & paint_mesh_pack.zip...`. Do not change any other line.
Validate `paint/stage6_export.py` with `py_compile` only. Do not change any other file.
