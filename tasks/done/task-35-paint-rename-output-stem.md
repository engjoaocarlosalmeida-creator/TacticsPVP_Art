# Task 35 — Rename the painting outputs to the `_paint` stem

## Objective

Rename the painting outputs from the `_autofix` stem to the `_paint` stem so each phase names its own files (phase 2 `_autofix`, phase 3 `_paint`). Prerequisite: task-34 done. Run tasks in alphabetical order from the tasks folder, one at a time.

New names (character `Lutador_F` is an example; the stem is derived from the character name, never hardcoded):

| Before | After |
|---|---|
| `Lutador_F_autofix_albedo2k.png` | `Lutador_F_paint_albedo2k.png` |
| `Lutador_F_autofix_painted2x.obj` | `Lutador_F_paint_2x.obj` |
| `Lutador_F_autofix_painted2x.mtl` | `Lutador_F_paint_2x.mtl` |
| `Lutador_F_autofix_idmap2k.png` | `Lutador_F_paint_idmap2k.png` |
| `Lutador_F_autofix_mesh_pack.zip` | `Lutador_F_paint_mesh_pack.zip` |

The `painted` drops from the OBJ name because the stem already says paint; the `2x` stays.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_2x.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_inspect_export_3d.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_blender_autorig.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json`

Do not edit any other file.

## Exact Requirements

Indentation: `paint_2x_blender.py` uses one tab per indent level. The three node files use 4 spaces per indent level. Match the existing indentation exactly in every patch.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 210–220 (11 lines)
   - `paint_2x_blender.py` lines 645–660 (16 lines)
   - `node_paint_2x.py` lines 1–20 (20 lines)
   - `node_paint_2x.py` lines 60–72 (13 lines)
   - `node_inspect_export_3d.py` lines 220–230 (11 lines)
   - `node_blender_autorig.py` lines 10–20 (11 lines)
2. In `paint_2x_blender.py`, in `paint_from_2x_views` ONLY (never in `paint_from_mv_batch`, lines 677–903): replace lines 215–219. Old (one tab indent):
	```
	stem = os.path.splitext(mesh_path).__getitem__(0)
	tex_png = stem + "_albedo2k.png"
	out_obj = stem + "_painted2x.obj"
	out_mtl = stem + "_painted2x.mtl"
	out_zip = stem + "_mesh_pack.zip"
	```
	New (one tab indent):
	```
	stem = os.path.join(character_dir, character_name + "_paint")
	tex_png = stem + "_albedo2k.png"
	out_obj = stem + "_paint_2x.obj"
	out_mtl = stem + "_paint_2x.mtl"
	out_zip = stem + "_paint_mesh_pack.zip"
	```
	`character_name` and `character_dir` are already defined above (lines 184–191) and `mesh_path` is already the active mesh in `character_dir` (line 195), so the new stem is in the same folder as before.
3. Line 651 (idmap): DO NOT EDIT. Verify it still derives the new name: with `tex_png` equal to `.../Lutador_F_paint_albedo2k.png`, line 651 must produce `.../Lutador_F_paint_idmap2k.png`. Report the resulting name in the RESULT.
4. Line 654: change the log text from `"[3.6] Exporting painted2x.obj & mesh_pack.zip..."` to `"[3.6] Exporting paint_2x.obj & paint_mesh_pack.zip..."`.
5. `node_paint_2x.py` line 13: `clean_files = [f for f in files if not f.endswith("_painted2x.obj")]` becomes `clean_files = [f for f in files if not f.endswith("_paint_2x.obj")]`.
6. `node_paint_2x.py` line 69: `tex_png = os.path.splitext(mesh_in).__getitem__(0) + "_albedo2k.png"` becomes `tex_png = os.path.join(mesh_dir, character_name + "_paint_albedo2k.png")`. (`mesh_dir` and `character_name` are defined at lines 51–56, above line 69.)
7. `node_inspect_export_3d.py` line 225: `.replace("_painted2x", "")` becomes `.replace("_paint_2x", "")`. The full line becomes: `base_cand = os.path.splitext(glb)[0].replace("_paint_2x", "") + "_albedo2k.png"`.
8. `node_blender_autorig.py` line 15: `"_painted2x.obj" in x` becomes `"_paint_2x.obj" in x`. This is a name-only update; the rig logic does not change. DO NOT change line 18 (the fallback path to a nonexistent hunyuan3d file); report it in the RESULT.
9. Workflow 03 JSON: node 2 widget `arquivo_existente` becomes `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\Lutador_F_paint_2x.obj`; node 3 `filename_prefix` becomes `3d/Lutador_F_paint_2x`. Do NOT edit `Last Time Model File` or any other field. Validate the JSON by loading it with python's `json` module (parse only, run nothing).
10. Full search (must run before finishing): `findstr` for `_painted2x`, `_albedo2k`, `_idmap2k` and `_mesh_pack` over `*.py` in the package folder, excluding `__pycache__` and `golden_place`. The only matches allowed afterwards are:
    - `paint_2x_blender.py` line 651 (idmap derivation — suffixes only, now produces the new name)
    - `paint_2x_blender.py` lines 697–701 (`paint_from_mv_batch` — out of scope, legacy, old names stay)
    - `node_blender_autorig.py` line 18 (dead fallback — out of scope)
    If any other old-name match appears, STOP and report it; do not guess a fix.
11. Do NOT edit: `paint_from_mv_batch` (lines 677–903), `blender_scripts/*`, `core/*`, `__init__.py`, workflows 02/04, phase-2 files. Do NOT delete the old `_autofix_*` paint files on disk (they are deleted only after the first successful rerun with the new names — not this task). Do NOT run Blender, ComfyUI, or the workflow. Do NOT touch `__pycache__` (regenerated on import).
12. Validate each edited `.py` file with `py_compile` only. `py_compile` proves syntax only.
13. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what changed, exact lines, `py_compile` output, full-search result) in a RESULT section at the end of this task file.

## Success Criteria

- The five new output names from the table above are produced by the renamed code.
- `py_compile` passes on all four edited `.py` files.
- The workflow 03 JSON parses and contains only the two widget changes above.
- The full search shows only the three allowed leftover matches.
- No other line changed (verified by reading the edited regions).

## Stop Criteria

- If any anchor line does not match exactly, stop and report; do not guess.
- If `py_compile` fails, stop.
- If the full search finds an unexpected old-name reference, stop and report.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Changed the phase 3 painting output stem in `paint_2x_blender.py` lines 215-219 and line 654. For `Lutador_F`, it derives `Lutador_F_paint_albedo2k.png`, `Lutador_F_paint_2x.obj`, `Lutador_F_paint_2x.mtl`, `Lutador_F_paint_mesh_pack.zip`, and line 651 derives `Lutador_F_paint_idmap2k.png`.
- Updated `node_paint_2x.py` lines 13 and 69, `node_inspect_export_3d.py` line 225, and `node_blender_autorig.py` line 15.
- Updated workflow 03 node 2 `arquivo_existente` and node 3 `filename_prefix`; left `Last Time Model File` and all other fields unchanged.
- `py_compile` output: no errors; all four edited `.py` files passed. Workflow 03 loaded successfully with `python -m json.tool`.
- Full-search result: no unexpected old-name match. Remaining `_painted2x` matches are only the allowed `paint_2x_blender.py` legacy block lines 699-701 and `node_blender_autorig.py` dead fallback line 18.
