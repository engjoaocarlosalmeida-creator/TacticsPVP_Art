# Task 39 — Stage 3: SegFormer parsing (`paint/stage3_parsing.py`)

## Objective

Extract step 3.3 (SegFormer semantic parsing) from `paint_from_2x_views` into a new module `paint/stage3_parsing.py` and add the stage-3 node to workflow 03. The old node 1 keeps working; nodes 2 and 3 are not rewired yet. Prerequisite: task-38 done. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py` (create)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (append one class)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\__init__.py` (register the new node only)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py` (delegate step 3.3 only)
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json` (add node 9, link S1 to S3)

Do not edit any other file. This task moves step 3.3 only. Do not move code that belongs to another step.

## Exact Requirements

Indentation: `paint_2x_blender.py` and the new `paint/stage3_parsing.py` use one tab per indent level. `node_paint_stages.py` and `__init__.py` use 4 spaces per indent level. Match the existing indentation exactly in every patch.

Line numbers below are as read before task-35; earlier tasks may have shifted them. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given lines, search for the exact snippet; if the snippet differs, STOP and report.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 9–22 (14 lines, `SEGFORMER_ONNX` and `_delight_albedo`)
   - `paint_2x_blender.py` lines 23–62 (40 lines, `_load_2x_view`, `_run_segformer_parsing`, `_map_segformer_to_material_groups`)
   - `paint_2x_blender.py` lines 245–263 (19 lines, views load and the 3.3 loop)
2. Create `paint/stage3_parsing.py` containing, verbatim: `SEGFORMER_ONNX` (line 9), `_SEGFORMER_SESSION = None` (line 10), `_delight_albedo` (lines 12–21), `_load_2x_view` (lines 23–32), `_run_segformer_parsing` (lines 34–54), `_map_segformer_to_material_groups` (lines 56–62), and a new function `parse_views(views_2x_dir, available_views, audit_dir)` that does current lines 245–262:
   - Load each view exactly as lines 245–250 (try `input_{k}_2x.png`, fall back to `input_{k}_nobg.png`, `views[k] = _load_2x_view(vp)`).
   - Print `[3.3] Running SegFormer semantic parsing...` (line 252).
   - Keep the `audit_names_map` dict (lines 253–257) and the loop (lines 258–262) that saves `stage2_{index:02d}_{k}_parsing.png` and builds `sem_maps[k] = _map_segformer_to_material_groups(raw_sem_map)`.
   - NEW: save the mapped sem maps as `sem_maps.npz` in the audit dir with `np.savez(os.path.join(audit_dir, "sem_maps.npz"), **sem_maps)` (keys are the view names, values are the uint8 arrays).
   - Return `(views, sem_maps, sem_maps_npz_path)`.
   Imports in the new module: `os, cv2, numpy as np, PIL.Image, onnxruntime as ort`. The stage module must NOT import anything from `paint_2x_blender.py` or from the package.
3. In `paint_2x_blender.py`: delete `SEGFORMER_ONNX` and `_SEGFORMER_SESSION` (lines 9–10), `_delight_albedo` (lines 12–21), `_load_2x_view` (lines 23–32), `_run_segformer_parsing` (lines 34–54) and `_map_segformer_to_material_groups` (lines 56–62); replace lines 245–262 with `views, sem_maps, sem_maps_npz = parse_views(views_2x_dir, available_views, audit_dir)`; add `from .paint.stage3_parsing import parse_views` after the existing imports. First verify with `findstr` that `SEGFORMER_ONNX` and `_SEGFORMER_SESSION` are referenced nowhere else in the file except inside `_run_segformer_parsing`; if they are, STOP and report.
4. Append class `TacticsPaintStage3Parsing` to `node_paint_stages.py`:
   - `INPUT_TYPES` required: `views_2x_dir` (`"STRING"`, `{"default": ""}`), `available_views` (`"STRING"`, `{"default": "front,back"}`).
   - `RETURN_TYPES = ("STRING",)`; `RETURN_NAMES = ("sem_maps_npz",)`; `FUNCTION = "run_stage3"`; `CATEGORY = "TacticsPVP/3D Pipeline"`.
   - `run_stage3`: split `available_views` on commas, call `parse_views(views_2x_dir, available_views, audit_dir)` with `audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_paint"`, and return `(sem_maps_npz_path,)`. Import `parse_views` from `.paint.stage3_parsing`.
   - Register in `__init__.py` the same way as stages 1–2: import the class, add it to `NODE_CLASS_MAPPINGS`, and add `"TacticsPaintStage3Parsing": "3. Parsing SegFormer",` to `NODE_DISPLAY_NAME_MAPPINGS`.
5. Workflow 03 JSON: add node id 9, type `TacticsPaintStage3Parsing`, title `3. Parsing SegFormer`, pos `[1080, 450]`, size `[440, 170]`; link stage-1 output 0 (`views_2x_dir`) to stage-3 input `views_2x_dir` (new link id 5) and stage-1 output 1 (`available_views`) to stage-3 input `available_views` (new link id 6). Set `last_node_id` to 9 and `last_link_id` to 6. Validate the JSON by loading it with python's `json` module (parse only, run nothing). Do NOT change nodes 1, 2, 3 or their links.
6. Do NOT: change SegFormer parameters (512 resize, mean `[0.485, 0.456, 0.406]`, std `[0.229, 0.224, 0.225]`, `CPUExecutionProvider`), change the 18-color palette, change the material-group mapping (11–15 to 0, 1–2 to 1, 4/7/17 to 2, 5/6/8/9/10 to 3), change audit file names, run SegFormer outside the stage function, run Blender, ComfyUI, or the workflow.
7. Validate the three `.py` files (`paint/stage3_parsing.py`, `node_paint_stages.py`, `paint_2x_blender.py`) with `py_compile` only. `py_compile` proves syntax only.
8. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what moved, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on all three `.py` files.
- The workflow 03 JSON parses; node 9 exists with the right type, title, position, and two links from stage 1.
- Node 1 and its links are unchanged.
- The moved functions are identical to the original lines; `parse_views` returns the same `views` and `sem_maps` the old lines produced, plus the `.npz` path.

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If `SEGFORMER_ONNX` or `_SEGFORMER_SESSION` is referenced elsewhere in the file, stop and report.
- If `py_compile` fails, stop.
- If the workflow JSON does not parse, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Created `paint/stage3_parsing.py` with the SegFormer constants, helpers, and `parse_views`, including audit `sem_maps.npz` persistence.
- Appended `TacticsPaintStage3Parsing` to `node_paint_stages.py` and registered it in `__init__.py`.
- Replaced the old SegFormer parsing block in `paint_2x_blender.py` with `parse_views` delegation and removed its duplicate helper constants/functions.
- Added workflow 03 node id 9 and links 5 and 6 from stage-1 outputs 0 and 1; set `last_node_id=9` and `last_link_id=6`.
- `py_compile` output: no errors for `paint/stage3_parsing.py`, `node_paint_stages.py`, and `paint_2x_blender.py`.
- Workflow 03 JSON parsed successfully; node 9 and both links passed read-only verification.
