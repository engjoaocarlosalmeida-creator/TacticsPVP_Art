# Task 36 — Remove the unused `mv_batch` painting path

## Objective

Remove the unused `paint_from_mv_batch` painting path from the active script. The code is preserved in the step-0 backup at `blender_scripts/golden_place/paint_20261209_pre_fase0/`. The main 2x-views path must keep working exactly as before. Prerequisite: task-35 done. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_2x.py`

Do not edit any other file.

## Exact Requirements

Indentation: `paint_2x_blender.py` uses one tab per indent level. `node_paint_2x.py` uses 4 spaces per indent level. Match the existing indentation exactly in every patch.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 670–680 (11 lines, boundary before the function)
   - `paint_2x_blender.py` lines 895–903 (9 lines, end of file)
   - `node_paint_2x.py` lines 1–10 (10 lines)
   - `node_paint_2x.py` lines 30–36 (7 lines)
   - `node_paint_2x.py` lines 43–62 (20 lines)
2. In `paint_2x_blender.py`, delete the entire function `paint_from_mv_batch`, lines 677–903: from `def paint_from_mv_batch(mesh_path, mv_images_batch):` through the end of the file, including its `finally:` block at lines 902–903. After the deletion the file must end with the end of `paint_from_2x_views` (its `finally:` cleanup block, currently lines 671–675). Verify no line in the file contains `mv_batch` or `mv_images` afterwards.
3. In `node_paint_2x.py`:
   a. Line 2: `from .paint_2x_blender import paint_from_2x_views, paint_from_mv_batch` becomes `from .paint_2x_blender import paint_from_2x_views`.
   b. Delete the `"mv_images": ("IMAGE",),` entry from `INPUT_TYPES` (line 34).
   c. Remove the `mv_images=None` parameter from `run_paint` (line 45): `def run_paint(self, clean_obj_path, views_2x_dir, concept_sheet_path="", clean_obj_override="", mv_images=None):` becomes `def run_paint(self, clean_obj_path, views_2x_dir, concept_sheet_path="", clean_obj_override=""):`
   d. Delete the `if mv_images is not None:` branch (lines 59–60) and the `else:` (line 61), dedenting the block that was under `else:` (lines 62–68) by one level so it runs directly. Old (lines 59–68; the `if`/`else` lines are at two-tab indent inside `run_paint`, their bodies at three tabs):
		```
		if mv_images is not None:
			out_obj, rep = paint_from_mv_batch(mesh_in, mv_images)
		else:
			target_input = concept_sheet_path.strip() if (concept_sheet_path and concept_sheet_path.strip()) else ""
			if not target_input:
				auto_sheet = os.path.join(mesh_dir, f"Concept_Full_{character_name}.png")
				target_input = auto_sheet if os.path.exists(auto_sheet) else (views_2x_dir or "").strip()
			if not target_input or not os.path.exists(target_input):
				raise FileNotFoundError(f"[ERRO DE ARQUIVO - TacticsPaint2XViews] Imagem Concept_Full ou pasta de vistas 2X nao encontrada: {target_input}. Acao: Verifique o caminho da imagem no no LoadHunyuan3DImage.")
			out_obj, rep = paint_from_2x_views(mesh_in, target_input)
		```
		New (the `else:` block dedented by one level, `if`/`else` lines removed):
		```
		target_input = concept_sheet_path.strip() if (concept_sheet_path and concept_sheet_path.strip()) else ""
		if not target_input:
			auto_sheet = os.path.join(mesh_dir, f"Concept_Full_{character_name}.png")
			target_input = auto_sheet if os.path.exists(auto_sheet) else (views_2x_dir or "").strip()
		if not target_input or not os.path.exists(target_input):
			raise FileNotFoundError(f"[ERRO DE ARQUIVO - TacticsPaint2XViews] Imagem Concept_Full ou pasta de vistas 2X nao encontrada: {target_input}. Acao: Verifique o caminho da imagem no no LoadHunyuan3DImage.")
		out_obj, rep = paint_from_2x_views(mesh_in, target_input)
		```
		If the block does not match exactly, STOP and report; do not guess.
4. Verify the workflow JSON (`03_Workflow_3D_Pintura_2K.json`) contains no link to `mv_images` (read-only check). If it does, STOP and report. Do NOT edit the workflow JSON in this task.
5. Do NOT edit: `paint_from_2x_views` (no change to the main path), `blender_scripts/*`, `core/*`, `golden_place` (the backup — never touch), `__init__.py`, any workflow. Do NOT run Blender, ComfyUI, or the workflow.
6. Validate both files with `py_compile` only. `py_compile` proves syntax only. Verify with `findstr` that `mv_batch` and `mv_images` return zero matches in both files. Verify the main path is unchanged except the listed edits by reading the edited regions.
7. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what was deleted, exact lines, `py_compile` output, `findstr` result) in a RESULT section at the end of this task file.

## Success Criteria

- `paint_from_mv_batch` is gone from `paint_2x_blender.py` (lines 677–903 deleted); the file ends with the `finally:` block of `paint_from_2x_views`.
- `node_paint_2x.py` has no `mv_images` input, parameter, or call; `run_paint` always takes the 2x-views path.
- `py_compile` passes on both files.
- `findstr` for `mv_batch` and `mv_images` returns zero matches in both files.
- The main path is unchanged except the listed edits.

## Stop Criteria

- If any anchor line or block does not match exactly, stop and report; do not guess.
- If `py_compile` fails, stop.
- If the workflow JSON contains a link to `mv_images`, stop and report.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Deleted the entire `paint_from_mv_batch` function and all following lines from `paint_2x_blender.py`; the file now ends with the `finally:` cleanup block of `paint_from_2x_views` around former lines 671-675.
- Removed the `mv_images` import, input, parameter, branch, and call from `node_paint_2x.py`; `run_paint` now calls `paint_from_2x_views` directly.
- Workflow 03 retains no `mv_images` link; its existing input declaration is not a link and the JSON was not edited.
- `py_compile` output: no errors for both edited `.py` files.
- `findstr` result: zero matches for `mv_batch` and `mv_images` in `paint_2x_blender.py` and `node_paint_2x.py`.
