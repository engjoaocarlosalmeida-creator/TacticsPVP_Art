# Task 44 — Stage 6: fix cfg key `texture_png` to `tex_png` (`paint/stage6_export.py`)

## Objective

Fix the one-key mismatch that breaks stage 6 (export): `export_painted` writes the Blender cfg with the key `"texture_png"`, but the Blender script `blender_scripts/paint_2x_views_V01.py` line 69 reads `cfg["tex_png"]`, so the run crashes with `KeyError: 'tex_png'` and no `_paint_2x.obj` is produced. Change only that key. Do not change any other file or line. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage6_export.py` (edit one line only)

Do not edit any other file. Do not edit the Blender script. This task changes one key in one line only.

## Exact Requirements

Indentation: `paint/stage6_export.py` uses one tab per indent level. Match the existing indentation exactly.

Line numbers below are as read on 09/12/2026. Anchor on the exact code text given, not on the numbers. If the snippet is not found at the given line, search for the exact snippet; if the snippet differs, STOP and report.

1. Read `paint/stage6_export.py` line 10 (1 line, the cfg dict):
   	cfg = {"input_mesh": active_mesh, "texture_png": atlas_final_png, "output_obj": out_obj, "apply_texture": True, "ao_bake_path": ""}
2. Change only the key `"texture_png"` to `"tex_png"` on that line, so it reads:
   	cfg = {"input_mesh": active_mesh, "tex_png": atlas_final_png, "output_obj": out_obj, "apply_texture": True, "ao_bake_path": ""}
   Do not change the value (`atlas_final_png`), any other key, or any other line. Do not change the Blender script `paint_2x_views_V01.py`.
3. Do NOT: run Blender, ComfyUI, or the workflow. Do NOT change the `.mtl` content, the zip contents, or the report lines.
4. Validate `paint/stage6_export.py` with `py_compile` only, using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`. `py_compile` proves syntax only.
5. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what changed, exact line, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on `paint/stage6_export.py`.
- Line 10 of `paint/stage6_export.py` reads `"tex_png": atlas_final_png`; no other line changed.

## Stop Criteria

- If the anchor snippet is not found or differs, stop and report; do not guess.
- If `py_compile` fails, stop and do NOT move the task.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Changed only `stage6_export.py` line 10: `"texture_png"` → `"tex_png"`.
- `py_compile` output: exit code 0; no output.
