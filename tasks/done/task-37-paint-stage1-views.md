# Task 37 — Stage 1: prepare the 2x views (`paint/stage1_views.py`)

## Objective

Extract step 3.1 (prepare the 2x views) from `paint_from_2x_views` into a new module `paint/stage1_views.py` and add the stage-1 node to workflow 03. The old node 1 keeps working; nothing is rewired yet. Prerequisite: task-36 done. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage1_views.py` (create)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\__init__.py` (create, empty)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (create)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\__init__.py` (register the new node only)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py` (delegate step 3.1 only)
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json` (add node 7 only)

Do not edit any other file. This task moves step 3.1 only. Do not move code that belongs to another step.

## Exact Requirements

Indentation: `paint_2x_blender.py` and the new `paint/stage1_views.py` use one tab per indent level. `node_paint_stages.py` and `__init__.py` use 4 spaces per indent level. Match the existing indentation exactly in every patch.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 87–120 (34 lines, `slice_and_upscale_views` start)
   - `paint_2x_blender.py` lines 121–179 (59 lines, rest of `slice_and_upscale_views`)
   - `paint_2x_blender.py` lines 182–215 (34 lines, `paint_from_2x_views` header and step 3.1)
2. Create `paint/stage1_views.py` containing, verbatim: `slice_and_upscale_views` (current lines 87–179) and a new function `prepare_2x_views(views_2x_dir_or_sheet, audit_dir)` that does current lines 199–214:
	```
	def prepare_2x_views(views_2x_dir_or_sheet, audit_dir):
		views_2x_dir = slice_and_upscale_views(views_2x_dir_or_sheet, output_dir=audit_dir)
		if not views_2x_dir or not os.path.isdir(views_2x_dir):
			raise FileNotFoundError(f"Invalid 2X views directory: {views_2x_dir_or_sheet}")
		available_views = ["front", "back"]
		side_src_check_2x = os.path.join(views_2x_dir, "input_side_2x.png")
		side_src_check_nobg = os.path.join(views_2x_dir, "input_side_nobg.png")
		if os.path.exists(side_src_check_2x) or os.path.exists(side_src_check_nobg):
			available_views = ["front", "side", "back"]
		for index, k in enumerate(available_views, start=1):
			src = os.path.join(views_2x_dir, f"input_{k}_2x.png")
			if not os.path.exists(src):
				src = os.path.join(views_2x_dir, f"input_{k}_nobg.png")
			if not os.path.exists(src):
				raise FileNotFoundError(f"Missing {k} 2X cutout in {views_2x_dir}")
			shutil.copy2(src, os.path.join(audit_dir, f"stage1_{index:02d}_{k}.png"))
		return views_2x_dir, available_views
	```
	Imports in the new module: `io, os, shutil, numpy as np, cv2` and `from PIL import Image` (the same imports `slice_and_upscale_views` uses; `rembg` stays lazily imported inside `slice_and_upscale_views` exactly as today). The stage module must NOT import anything from `paint_2x_blender.py` or from the package.
3. Create `paint/__init__.py` as an empty file (it makes `paint/` a package).
4. In `paint_2x_blender.py`: delete `slice_and_upscale_views` (lines 87–179); replace lines 199–214 with `views_2x_dir, available_views = prepare_2x_views(views_2x_dir_or_sheet, audit_dir)`; add `from .paint.stage1_views import prepare_2x_views` after the existing imports. Do NOT change lines 196–198 (the audit wipe stays in the old path).
5. Create `node_paint_stages.py` with class `TacticsPaintStage1Views`:
   - `INPUT_TYPES` required: `concept_sheet_path` (`"STRING"`, `{"default": "", "forceInput": True}`), `views_2x_dir` (`"STRING"`, `{"default": r"J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F"}`).
   - `RETURN_TYPES = ("STRING", "STRING")`; `RETURN_NAMES = ("views_2x_dir", "available_views")`; `FUNCTION = "run_stage1"`; `CATEGORY = "TacticsPVP/3D Pipeline"`.
   - `run_stage1`: first wipe and recreate the audit dir with the same two lines as the old code (`shutil.rmtree(audit_dir, ignore_errors=True)` then `os.makedirs(audit_dir, exist_ok=True)`, with `audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_paint"`), then call `prepare_2x_views` with `views_input = concept_sheet_path if given else views_2x_dir`, and return `(views_2x_dir, ",".join(available_views))`. Imports: `os, shutil` and `from .paint.stage1_views import prepare_2x_views`.
6. In `__init__.py`: add `from .node_paint_stages import TacticsPaintStage1Views` after the existing node imports, add `"TacticsPaintStage1Views": TacticsPaintStage1Views,` to `NODE_CLASS_MAPPINGS`, and add `"TacticsPaintStage1Views": "1. Vistas 2X",` to `NODE_DISPLAY_NAME_MAPPINGS`.
7. Workflow 03 JSON: add node id 7, type `TacticsPaintStage1Views`, title `1. Vistas 2X`, pos `[80, 450]`, size `[440, 170]`, inputs `concept_sheet_path` / `views_2x_dir` (both unlinked; widget values `""` and the Lutador_F folder), outputs `views_2x_dir` / `available_views` (no links yet). Set `last_node_id` to 7. Validate the JSON by loading it with python's `json` module (parse only, run nothing). Do NOT change nodes 1, 2, 3 or any link.
8. Do NOT: change slice/upscale behavior (same 3-column crops, same `rembg` fallback, same Lanczos 2x, same `input_{k}_2x.png` names), change any audit file name, create the character folder, run Blender, ComfyUI, or the workflow.
9. Validate the three `.py` files (`paint/stage1_views.py`, `node_paint_stages.py`, `paint_2x_blender.py`) with `py_compile` only. `py_compile` proves syntax only.
10. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what moved, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on all three `.py` files.
- The workflow 03 JSON parses; node 7 exists with the right type, title, position, widget values, and no links.
- Node 1 and its links are unchanged.
- `slice_and_upscale_views` in the new module is identical to the moved lines; `prepare_2x_views` returns the same values the old lines 199–214 produced.

## Stop Criteria

- If any anchor line or block does not match exactly, stop and report; do not guess.
- If `py_compile` fails, stop.
- If the workflow JSON does not parse, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Created `paint/stage1_views.py` with the moved `slice_and_upscale_views` implementation and new `prepare_2x_views`; created empty `paint/__init__.py`.
- Created `node_paint_stages.py` with `TacticsPaintStage1Views` and registered it in `__init__.py`.
- In `paint_2x_blender.py`, removed `slice_and_upscale_views` and replaced the old stage-1 block with `prepare_2x_views` delegation.
- Added workflow 03 node id 7 with type `TacticsPaintStage1Views`, title `1. Vistas 2X`, position `[80, 450]`, size `[440, 170]`, unlinked inputs/outputs, and set `last_node_id` to 7.
- `py_compile` output: no errors for `paint/stage1_views.py`, `node_paint_stages.py`, and `paint_2x_blender.py`.
- Workflow 03 JSON parsed successfully and node 7 fields/link state passed read-only verification.
