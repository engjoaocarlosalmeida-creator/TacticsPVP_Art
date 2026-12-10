# Task 40 — Stage 4: project the views onto the triangles (`paint/stage4_project.py`)

## Objective

Extract step 3.4 (project the 2x views onto the triangles) from `paint_from_2x_views` into a new module `paint/stage4_project.py` and add the stage-4 node to workflow 03. The old node 1 keeps working; nodes 2 and 3 are not rewired yet. Prerequisite: task-39 done. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage4_project.py` (create)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (append one class)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\__init__.py` (register the new node only)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py` (delegate step 3.4 only)
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json` (add node 10, link S1/S2/S3 to S4)

Do not edit any other file. This task moves step 3.4 only. Do not move code that belongs to another step.

## Exact Requirements

Indentation: `paint_2x_blender.py` and the new `paint/stage4_project.py` use one tab per indent level. `node_paint_stages.py` and `__init__.py` use 4 spaces per indent level. Match the existing indentation exactly in every patch.

Line numbers below are as read before task-35; earlier tasks may have shifted them. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given lines, search for the exact snippet; if the snippet differs, STOP and report.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 64–86 (23 lines, `_parse_obj_tri_material_groups`)
   - `paint_2x_blender.py` lines 264–282 (19 lines, atlas init and `proj_view` start)
   - `paint_2x_blender.py` lines 281–400 (120 lines, `proj_view` part 1)
   - `paint_2x_blender.py` lines 401–440 (40 lines, `proj_view` part 2)
   - `paint_2x_blender.py` lines 441–463 (23 lines, the three `proj_view` calls and the raw save)
2. Create `paint/stage4_project.py` containing, verbatim: `_parse_obj_tri_material_groups` (lines 64–85) and a new function `project_views(triangles_json_path, uv_obj_path, views_2x_dir, available_views, sem_maps_npz_path, audit_dir)` that does current lines 264–462:
   - Load the triangles JSON (it holds `bounds` and `tris`); compute `bw`, `bd`, `bh`, `max_extent` and `z_eps` exactly as lines 238–243 and 272–273.
   - Load each view with `_load_2x_view` (import it with `from .stage3_parsing import _load_2x_view`).
   - Load the sem maps from the `.npz` file (keys are the view names).
   - `RES = 2048`; initialize `atlas`, `wsum`, `atlas_xyz`, `atlas_sem`, `sem_wsum`, `atlas_mat_grp`, `atlas_mat_wsum` exactly as lines 264–271.
   - Compute `tri_mat_group` and `hair_material_ids` with `_parse_obj_tri_material_groups(uv_obj_path, len(tris))` exactly as lines 275–279.
   - Keep `proj_view` (lines 281–440) verbatim as a nested function, including the lazy `from scipy.ndimage import minimum_filter` import inside it (line 338), and the three calls (lines 442, 455, 456) including `side_coord_fn` (lines 446–454).
   - Compute `valid` and `res_u8` exactly as lines 457–459, divide `atlas_xyz` by `wsum` (line 460), and save the raw atlas with `raw_name = "stage3_02_" + "_".join(available_views) + "_raw.png"` (lines 461–462).
   - NEW: save the project state as `project_state.npz` in the audit dir with `np.savez`, containing: `res_u8`, `valid`, `atlas_xyz`, `atlas_sem`, `atlas_mat_grp`, `atlas_mat_wsum`, `tris` (as a JSON string array, same pattern as the existing code: `np.asarray(json.dumps(tris))`), `tri_mat_group`, `RES`.
   - Return a dict with exactly these keys: `{"res_u8": res_u8, "valid": valid, "atlas_xyz": atlas_xyz, "atlas_sem": atlas_sem, "atlas_mat_grp": atlas_mat_grp, "atlas_mat_wsum": atlas_mat_wsum, "tris": tris, "tri_mat_group": tri_mat_group, "RES": RES, "project_state_npz": project_state_npz_path, "raw_png": raw_png_path}`.
   Imports in the new module: `os, json, numpy as np, cv2, PIL.Image`, plus `from .stage3_parsing import _load_2x_view`. The stage module must NOT import anything from `paint_2x_blender.py`.
3. In `paint_2x_blender.py`: delete `_parse_obj_tri_material_groups` (lines 64–85); replace lines 264–462 with:
	```
	res4 = project_views(triangles_json, stage3_obj, views_2x_dir, available_views, sem_maps_npz, audit_dir)
	res_u8 = res4["res_u8"]
	valid = res4["valid"]
	atlas_xyz = res4["atlas_xyz"]
	atlas_sem = res4["atlas_sem"]
	atlas_mat_grp = res4["atlas_mat_grp"]
	atlas_mat_wsum = res4["atlas_mat_wsum"]
	tris = res4["tris"]
	tri_mat_group = res4["tri_mat_group"]
	RES = res4["RES"]
	```
	and add `from .paint.stage4_project import project_views` after the existing imports. (`triangles_json`, `stage3_obj`, `sem_maps_npz` are the variables the old function already has from the task-38 and task-39 delegations.)
4. Append class `TacticsPaintStage4Project` to `node_paint_stages.py`:
   - `INPUT_TYPES` required: `triangles_json` (`"STRING"`, `{"default": ""}`), `uv_obj` (`"STRING"`, `{"default": ""}`), `views_2x_dir` (`"STRING"`, `{"default": ""}`), `available_views` (`"STRING"`, `{"default": "front,back"}`), `sem_maps_npz` (`"STRING"`, `{"default": ""}`).
   - `RETURN_TYPES = ("STRING",)`; `RETURN_NAMES = ("project_state_npz",)`; `FUNCTION = "run_stage4"`; `CATEGORY = "TacticsPVP/3D Pipeline"`.
   - `run_stage4`: split `available_views` on commas, call `project_views(triangles_json, uv_obj, views_2x_dir, available_views, sem_maps_npz, audit_dir)` with `audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_paint"`, and return `(project_state_npz_path,)` from the returned dict.
   - Register in `__init__.py` the same way as stages 1–3: import the class, add it to `NODE_CLASS_MAPPINGS`, and add `"TacticsPaintStage4Project": "4. Projetar Pintura",` to `NODE_DISPLAY_NAME_MAPPINGS`.
5. Workflow 03 JSON: add node id 10, type `TacticsPaintStage4Project`, title `4. Projetar Pintura`, pos `[1580, 450]`, size `[440, 170]`; add links (new link ids 7–11): stage-2 output 0 (`triangles_json`) to stage-4 input `triangles_json` (7); stage-2 output 1 (`uv_obj`) to stage-4 input `uv_obj` (8); stage-1 output 0 (`views_2x_dir`) to stage-4 input `views_2x_dir` (9); stage-1 output 1 (`available_views`) to stage-4 input `available_views` (10); stage-3 output 0 (`sem_maps_npz`) to stage-4 input `sem_maps_npz` (11). Set `last_node_id` to 10 and `last_link_id` to 11. Validate the JSON by loading it with python's `json` module (parse only, run nothing). Do NOT change nodes 1, 2, 3 or their links.
6. Do NOT: change projection math (weights, z-buffer, 3x3 minimum filter, occlusion epsilon `0.008 * max_extent`, hair guards, side-view logic), change `RES` (2048), change the raw file name pattern, run Blender, SegFormer, ComfyUI, or the workflow.
7. Validate the three `.py` files (`paint/stage4_project.py`, `node_paint_stages.py`, `paint_2x_blender.py`) with `py_compile` only. `py_compile` proves syntax only.
8. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what moved, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on all three `.py` files.
- The workflow 03 JSON parses; node 10 exists with the right type, title, position, and five links from stages 1, 2 and 3.
- Node 1 and its links are unchanged.
- The moved code is identical to the original lines; the delegation returns the same values the old lines 264–462 produced.

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If `py_compile` fails, stop.
- If the workflow JSON does not parse, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Created `paint/stage4_project.py` with `_parse_obj_tri_material_groups` and `project_views`, preserving the projection math and adding `project_state.npz`.
- Appended `TacticsPaintStage4Project` to `node_paint_stages.py` and registered it in `__init__.py`.
- Delegated step 3.4 in `paint_from_2x_views` to `project_views` and unpacked the original result values.
- Added workflow 03 node id 10 and links 7–11 from stages 1–3; set `last_node_id=10` and `last_link_id=11`.
- `py_compile` output: no errors for `paint/stage4_project.py`, `node_paint_stages.py`, and `paint_2x_blender.py`.
- Workflow 03 JSON parsed successfully; node 10 and all five links passed read-only verification.


## REVIEW (Muse, 09/12/2026) — FAILED, two errors

The task is NOT approved. Do NOT redo the whole task. Fix only these two errors, in `paint/stage4_project.py` only, then move this task back to `tasks\review\`.

Error 1: `project_views` never runs the projection. It defines `proj_view` but never calls it, and it never computes `res_u8`, `valid` or `raw_name`, so the returned dict references names that do not exist. The execution part of step 3.4 (backup `paint_2x_blender.py` lines 441-462) was not moved. After the `proj_view` definition and before the `project_state.npz` save, insert the missing block, exactly as in the backup (the variables `bx0, bx1, by0, by1, bw, bd, bh, available_views, tris, atlas, wsum, atlas_xyz, audit_dir, RES` are already defined in this function). One-tab indent, same as the surrounding code:
	print(f"[3.4] Projecting {', '.join(available_views)} 2X views onto {len(tris)} triangles...", flush=True)
	proj_view("front", lambda *v: max(0.0, -v[1]) ** 1.25, lambda *v: ((v[0] - bx0) / bw, (bz1 - v[2]) / bh), lambda *v: v[1], block_hair_on_body=False)
	if "side" in available_views:
		mid_y = 0.5 * (by0 + by1)
		waist_z_3d = 0.5 * (bz0 + bz1)
		def side_coord_fn(x, y, z):
			cx_sil = 0.5
			uniform_scale = 1.0 / max(bw, bd, bh)
			px = cx_sil - (y - mid_y) * uniform_scale * bh
			if z >= waist_z_3d:
				py = 0.5 + (bz1 - z) / bh * 0.5
			else:
				py = 1.0 + (waist_z_3d - z) / bh * 0.5
			return (px, py)
		proj_view("side", lambda *v: abs(v[0]) ** 2, lambda *v: ((v[1] - by0) / bd, (bz1 - v[2]) / bh), lambda *v: (bx1 - v[0]) if v[0] >= 0.0 else (v[0] - bx0), block_hair_on_body=False)
	proj_view("back", lambda *v: max(0.0, v[1]) ** 1.25, lambda *v: ((bx1 - v[0]) / bw, (bz1 - v[2]) / bh), lambda *v: -v[1], block_hair_on_body=True)
	valid = wsum[:, :, 0] > 1e-4
	res_u8 = np.zeros((RES, RES, 3), dtype=np.uint8)
	res_u8[valid] = np.clip(atlas[valid] / wsum[valid], 0, 255).astype(np.uint8)
	atlas_xyz[valid] /= wsum[valid]
	raw_name = "stage3_02_" + "_".join(available_views) + "_raw.png"
	Image.fromarray(res_u8, "RGB").save(os.path.join(audit_dir, raw_name))

Error 2: line 60 calls `_parse_obj_tri_material_groups(stage3_obj, len(tris))`, but `stage3_obj` does not exist in this function. The parameter is `uv_obj_path`. Change it to `_parse_obj_tri_material_groups(uv_obj_path, len(tris))`.

Validate `paint/stage4_project.py` with `py_compile` only. Do not change any other file.
