# Task 41 — Stage 5: finish the atlas (`paint/stage5_finish.py`)

## Objective

Extract step 3.5 (close 3D UV seams, apply the AO bake, generate the ID map) from `paint_from_2x_views` into a new module `paint/stage5_finish.py`, save a copy of the AO used in the character folder, and add the stage-5 node to workflow 03. The old node 1 keeps working; nodes 2 and 3 are not rewired yet. Prerequisite: task-40 done. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage5_finish.py` (create)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (append one class)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\__init__.py` (register the new node only)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py` (delegate step 3.5 only)
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json` (add node 11, link S4 to S5)

Do not edit any other file. This task moves step 3.5 only. Do not move code that belongs to another step.

## Exact Requirements

Indentation: `paint_2x_blender.py` and the new `paint/stage5_finish.py` use one tab per indent level. `node_paint_stages.py` and `__init__.py` use 4 spaces per indent level. Match the existing indentation exactly in every patch.

Line numbers below are as read before task-35; earlier tasks may have shifted them. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given lines, search for the exact snippet; if the snippet differs, STOP and report.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 464–560 (97 lines, seam closing part 1)
   - `paint_2x_blender.py` lines 561–652 (92 lines, seam closing part 2, bilateral, AO, idmap)
2. Create `paint/stage5_finish.py` with the function `finish_atlas(res_u8, valid, atlas_xyz, atlas_sem, atlas_mat_grp, atlas_mat_wsum, tris, tri_mat_group, RES, ao_bake_path, character_name, character_dir, audit_dir)` that does current lines 464–652 verbatim, with the new persistent save added:
   - Keep the full seam closing loop, the bilateral filter (`cv2.bilateralFilter(res_u8, 5, 50, 50)`), the `stage4_01_3d_seam_closed.png` save, the AO multiplication (`atlas = atlas * (0.78 + 0.22 * ao_float)` after resizing the AO to 2048x2048 if needed), the `stage4_02_atlas_final.png` save, and the idmap generation (lines 642–652, `idmap_png = os.path.join(character_dir, character_name + "_paint_idmap2k.png")`, `cv2.imwrite(idmap_png, idmap_bgr)`, print).
   - NEW: after the AO is applied (right after line 639, the `atlas = np.clip(atlas, 0, 255).astype(np.uint8)` line), save a copy of the AO image used as `<character_dir>/<character_name>_paint_ao_used.png` (fixed name, overwrite each run). Copy the resized AO image if the AO was resized, else copy the original AO file. If `ao_bake_path` does not exist, skip the save and do not fail. Do NOT create the character folder: if it does not exist, the mesh check in the caller already raised before this function runs.
   - Return a dict with exactly these keys: `{"atlas": atlas, "atlas_final_png": atlas_final_png_path, "ao_used_png": ao_used_png_path_or_None, "idmap_png": idmap_png}`.
   Imports in the new module: `os, json, numpy as np, cv2, PIL.Image, scipy.ndimage, cv2.inpaint, scipy.ndimage.grey_dilation`. The stage module must NOT import anything from `paint_2x_blender.py` or from the package.
3. In `paint_2x_blender.py`: replace lines 464–652 with:
	```
	res5 = finish_atlas(res_u8, valid, atlas_xyz, atlas_sem, atlas_mat_grp, atlas_mat_wsum, tris, tri_mat_group, RES, ao_bake_path, character_name, character_dir, audit_dir)
	atlas = res5["atlas"]
	atlas_final_png = res5["atlas_final_png"]
	ao_used_png = res5["ao_used_png"]
	idmap_png = res5["idmap_png"]
	```
	and add `from .paint.stage5_finish import finish_atlas` after the existing imports. (`ao_bake_path` is the variable from the task-38 delegation.)
4. Append class `TacticsPaintStage5Finish` to `node_paint_stages.py`:
   - `INPUT_TYPES` required: `project_state_npz` (`"STRING"`, `{"default": ""}`), `clean_obj_path` (COMBO, same `_scan_clean_objs()` as node 1 — import it with `from .node_paint_2x import _scan_clean_objs`).
   - `RETURN_TYPES = ("STRING", "STRING")`; `RETURN_NAMES = ("atlas_final_png", "idmap_png")`; `FUNCTION = "run_stage5"`; `CATEGORY = "TacticsPVP/3D Pipeline"`.
   - `run_stage5`: derive `character_name`, `character_dir` and `active_mesh` exactly as `paint_from_2x_views` lines 184–195; load the `.npz` (keys: `res_u8`, `valid`, `atlas_xyz`, `atlas_sem`, `atlas_mat_grp`, `atlas_mat_wsum`, `tris` as a JSON string, `tri_mat_group`, `RES`); compute `ao_bake_path = os.path.splitext(active_mesh)[0] + "_ao_bake.png"`; call `finish_atlas(...)`; return `(atlas_final_png, idmap_png)` from the returned dict.
   - Register in `__init__.py` the same way as stages 1–4: import the class, add it to `NODE_CLASS_MAPPINGS`, and add `"TacticsPaintStage5Finish": "5. Acabamento",` to `NODE_DISPLAY_NAME_MAPPINGS`.
5. Workflow 03 JSON: add node id 11, type `TacticsPaintStage5Finish`, title `5. Acabamento`, pos `[2080, 450]`, size `[440, 170]`; add links (new link ids 12–13): stage-4 output 0 (`project_state_npz`) to stage-5 input `project_state_npz` (12); `clean_obj_path` is a widget with the same value as node 1's (no link, id 13 is not used — set `last_link_id` to 12). Set `last_node_id` to 11 and `last_link_id` to 12. Validate the JSON by loading it with python's `json` module (parse only, run nothing). Do NOT change nodes 1, 2, 3 or their links.
6. Do NOT: change seam closing (dilate 15px, inpaint 10px, bilateral 5/50/50), change the AO factor (`0.78 + 0.22 * AO`, max 22% darkening), change the idmap generation, change audit file names, run Blender, ComfyUI, or the workflow.
7. Validate the three `.py` files (`paint/stage5_finish.py`, `node_paint_stages.py`, `paint_2x_blender.py`) with `py_compile` only. `py_compile` proves syntax only.
8. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what moved, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on all three `.py` files.
- The workflow 03 JSON parses; node 11 exists with the right type, title, position, and one link from stage 4.
- Node 1 and its links are unchanged.
- The moved code is identical to the original lines; the delegation returns the same values the old lines 464–652 produced.
- The AO used is saved with the exact name `<character_name>_paint_ao_used.png` in the character folder when the AO file exists.

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If `py_compile` fails, stop.
- If the workflow JSON does not parse, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Created `paint/stage5_finish.py` with `finish_atlas`, preserving seam closing, bilateral filtering, AO application, atlas final save, and fixed `_paint_idmap2k.png` output.
- Added the AO-used persistence as `_paint_ao_used.png` when the AO file exists.
- Appended `TacticsPaintStage5Finish` to `node_paint_stages.py` and registered it in `__init__.py`.
- Delegated step 3.5 in `paint_from_2x_views` to `finish_atlas` and unpacked the atlas, final PNG, AO-used, and idmap outputs.
- Added workflow 03 node id 11 and link 12 from stage-4 output 0; set `last_node_id=11` and `last_link_id=12`.
- `py_compile` output: no errors for `paint/stage5_finish.py`, `node_paint_stages.py`, and `paint_2x_blender.py`.
- Workflow 03 JSON parsed successfully; node 11 and link 12 passed read-only verification.


## REVIEW (Muse, 09/12/2026) — FAILED, one error

The task is NOT approved. Do NOT redo the whole task. Fix only this one error, in `paint/stage5_finish.py` only, then move this task back to `tasks\review\`.

Error: the file uses `distance_transform_edt` (line 106) and `KDTree` (lines 122 and 150) but never imports them, so `finish_atlas` raises `NameError` at runtime. Add these two import lines after the existing imports:
	from scipy.ndimage import distance_transform_edt
	from scipy.spatial import KDTree
Validate `paint/stage5_finish.py` with `py_compile` only. Do not change any other file.
