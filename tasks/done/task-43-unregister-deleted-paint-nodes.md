# Task 43 — Unregister the two nodes that import the deleted `paint_from_2x_views` (`__init__.py`, `node_paint_2x.py`)

## Objective

Task-42 deleted `paint_from_2x_views` from `paint_2x_blender.py`, but two node files still import it, so the whole `TacticsPVP_BlenderPipeline` package fails to load in ComfyUI (`ImportError` at startup, all nodes missing, including the six stage nodes). Remove the two broken node registrations from `__init__.py` and remove the broken import from `node_paint_2x.py` so the package loads again. Neither node is used by any workflow (checked 09/12/2026: no workflow uses `TacticsPaint2XViews` or `TacticsPostProcessGLB`). Do not delete any file; both node files stay on disk for a later task that rewires the postprocess pipeline to the stage modules. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\__init__.py` (delete six lines only)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_2x.py` (delete one line only)

Do not edit any other file.

## Exact Requirements

Indentation: both files use 4 spaces per indent level. Match the existing indentation exactly.

Line numbers below are as read on 09/12/2026. Anchor on the exact code text given, not on the numbers. If a line is not found or differs, STOP and report; do not guess.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `__init__.py` lines 1–51 (51 lines, the whole file)
   - `node_paint_2x.py` lines 1–10 (10 lines, imports)
2. In `__init__.py`, delete exactly these six lines:
   - Line 4: `from .node_paint_2x import TacticsPaint2XViews`
   - Line 6: `from .node_postprocess_pipeline import TacticsPostProcessGLB`
   - Line 20: `    "TacticsPaint2XViews": TacticsPaint2XViews,`
   - Line 22: `    "TacticsPostProcessGLB": TacticsPostProcessGLB,`
   - Line 38: `    "TacticsPaint2XViews": "Blender: Fatiar 2X & Pintura Z-Buffer (.obj + .mtl)",`
   - Line 40: `    "TacticsPostProcessGLB": "Blender: Pipeline Completo 3D -> GLB",`
   Do not change any other line in `__init__.py`. The six stage nodes and all other nodes stay registered.
3. In `node_paint_2x.py`, delete exactly one line:
   - Line 3: `from .paint_2x_blender import paint_from_2x_views`
   This deletion is REQUIRED, not optional: `node_paint_stages.py` line 9 imports `_scan_clean_objs` from `node_paint_2x`, so if this import stays, the package still fails to load even after step 2. Do not change any other line in `node_paint_2x.py`. Do not delete the file. The `run_paint` function in that file still references `paint_from_2x_views` (line 64); leave it as is — the node is unregistered and used by no workflow, so it never runs.
4. Validate both `.py` files (`__init__.py`, `node_paint_2x.py`) with `py_compile` only. `py_compile` proves syntax only. Do NOT run ComfyUI.
5. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what was removed, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on both `.py` files.
- `__init__.py` no longer imports or registers `TacticsPaint2XViews` or `TacticsPostProcessGLB`.
- `node_paint_2x.py` no longer imports `paint_from_2x_views`.
- All other imports and registrations in `__init__.py` are unchanged (the six stage nodes and the other nodes stay registered).
- `node_paint_2x.py` and `node_postprocess_pipeline.py` still exist on disk, unchanged except for the one deleted import line in `node_paint_2x.py`.

## Stop Criteria

- If any anchor line is not found or differs, stop and report; do not guess.
- If `py_compile` fails, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT
- `__init__.py`: Removed 6 lines (imports and registrations of `TacticsPaint2XViews` and `TacticsPostProcessGLB`).
- `node_paint_2x.py`: Removed 1 line (`from .paint_2x_blender import paint_from_2x_views`).
- Validation: `py_compile` completed successfully with exit code 0.
