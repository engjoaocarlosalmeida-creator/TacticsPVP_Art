# Task 38 — Stage 2: UV and triangles (`paint/stage2_uv.py`)

## Objective

Extract step 3.2 (Blender UV and triangle extraction) from `paint_from_2x_views` into a new module `paint/stage2_uv.py`, save the triangles JSON to the character folder, and add the stage-2 node to workflow 03. The old node 1 keeps working; nodes 2 and 3 are not rewired yet. Prerequisite: task-37 done. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage2_uv.py` (create)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (append one class)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\__init__.py` (register the new node only)
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint_2x_blender.py` (delegate step 3.2 only)
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json` (add node 8, link S1 to S2)

Do not edit any other file. This task moves step 3.2 only. Do not move code that belongs to another step.

## Exact Requirements

Indentation: `paint_2x_blender.py` and the new `paint/stage2_uv.py` use one tab per indent level. `node_paint_stages.py` and `__init__.py` use 4 spaces per indent level. Match the existing indentation exactly in every patch.

Line numbers below are as read before task-35; earlier tasks may have shifted them. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given lines, search for the exact snippet; if the snippet differs, STOP and report.

1. Read plan (maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation):
   - `paint_2x_blender.py` lines 182–200 (19 lines, header and character derivation)
   - `paint_2x_blender.py` lines 215–245 (31 lines, stem, temp files, Blender call, audit copy, bounds)
2. Create `paint/stage2_uv.py` with the function `extract_uv_triangles(mesh_path, character_name, character_dir, audit_dir, blender_exe, paint_script)` that does current lines 220–243, with the new persistent save added:
   - Create the temp files with `tempfile.mkstemp` (`uv_obj`, `uv_dump`, `cfg_file`) exactly as lines 220–225.
   - `ao_bake_path = os.path.splitext(mesh_path)[0] + "_ao_bake.png"` (line 227; here `mesh_path` is the active mesh passed by the caller).
   - Write the cfg JSON exactly as line 228 (`{"input_mesh": mesh_path, "uv_obj": uv_obj, "dump_json": uv_dump, "apply_texture": False, "ao_bake_path": ao_bake_path}`).
   - Print `[3.2] Running Blender UV & triangle extraction...` (line 229).
   - Run Blender with the same arguments as line 230 (`[blender_exe, "-b", "--factory-startup", "--python-exit-code", "1", "-P", paint_script, "--", cfg_file]`, `capture_output=True, text=True, creationflags=0x08000000`).
   - Check the return code and that `uv_dump` exists exactly as lines 231–232.
   - Copy `uv_obj` to `audit_dir/stage3_01_uv_unwrapped.obj` exactly as lines 233–234.
   - Load the data with `data = json.load(open(uv_dump, "r", encoding="utf-8"))` (line 236).
   - NEW: save the loaded data to the character folder as `<character_dir>/<character_name>_paint_triangles.json` (fixed name, overwrite each run) with `json.dump(data, open(triangles_json_path, "w", encoding="utf-8"))`. Do this right after loading `uv_dump`, before returning. Do NOT create the character folder: if it does not exist, the mesh check in the caller already raised before this function runs.
   - Return a dict with exactly these keys: `{"stage3_obj": stage3_obj, "triangles_json": triangles_json_path, "data": data, "ao_bake_path": ao_bake_path, "uv_obj": uv_obj, "uv_dump": uv_dump, "cfg_file": cfg_file}`.
   Imports in the new module: `os, json, shutil, subprocess, tempfile`. The stage module must NOT import anything from `paint_2x_blender.py` or from the package. The function does NOT delete the temp files; the caller deletes them.
3. In `paint_2x_blender.py`: replace lines 220–235 with:
	```
	res2 = extract_uv_triangles(active_mesh, character_name, character_dir, audit_dir, BLENDER_EXE, PAINT_SCRIPT)
	stage3_obj = res2["stage3_obj"]
	triangles_json = res2["triangles_json"]
	data = res2["data"]
	ao_bake_path = res2["ao_bake_path"]
	uv_obj = res2["uv_obj"]
	uv_dump = res2["uv_dump"]
	cfg_file = res2["cfg_file"]
	```
	and add `from .paint.stage2_uv import extract_uv_triangles` after the existing imports. Keep lines 236–243 (bounds computation from `data`) unchanged — they now read `data` from the dict. The existing `finally:` block (currently lines 671–675) still deletes `uv_obj`, `uv_dump` and `cfg_file`; those variables now come from the dict unpacking, so the `finally:` works unchanged.
4. Append class `TacticsPaintStage2UV` to `node_paint_stages.py`:
   - `INPUT_TYPES` required: `clean_obj_path` (COMBO, same `_scan_clean_objs()` as node 1 — import it with `from .node_paint_2x import _scan_clean_objs`), `views_2x_dir` (`"STRING"`, `{"default": ""}`) as an ordering input only: it forces the stage-1 node to run before stage 2 so the audit wipe happens first. The stage function does NOT use it.
   - `RETURN_TYPES = ("STRING", "STRING")`; `RETURN_NAMES = ("triangles_json", "uv_obj")`; `FUNCTION = "run_stage2"`; `CATEGORY = "TacticsPVP/3D Pipeline"`.
   - `run_stage2`: derive `character_name`, `character_dir` and `active_mesh` exactly as `paint_from_2x_views` lines 184–195 (same validation and same error messages); call `extract_uv_triangles(active_mesh, character_name, character_dir, audit_dir, BLENDER_EXE, PAINT_SCRIPT)` importing `BLENDER_EXE`/`PAINT_SCRIPT` from `.paint_2x_blender`; then delete the three temp files (`uv_obj`, `uv_dump`, `cfg_file`) if they exist; return `(triangles_json, stage3_obj)`. Do NOT wipe the audit dir (stage 1 already did).
   - Register in `__init__.py` the same way as stage 1: import the class, add it to `NODE_CLASS_MAPPINGS`, and add `"TacticsPaintStage2UV": "2. UV e Triângulos",` to `NODE_DISPLAY_NAME_MAPPINGS`.
5. Workflow 03 JSON: add node id 8, type `TacticsPaintStage2UV`, title `2. UV e Triângulos`, pos `[580, 450]`, size `[440, 170]`; link stage-1 output 0 (`views_2x_dir`) to stage-2 input `views_2x_dir` (new link id 4); `clean_obj_path` is a widget with the same value as node 1's. Set `last_node_id` to 8 and `last_link_id` to 4. Validate the JSON by loading it with python's `json` module (parse only, run nothing). Do NOT change nodes 1, 2, 3 or their links.
6. Do NOT: change the Blender call (same arguments, same `PAINT_SCRIPT`), change Smart Project parameters (they live in the Blender script, untouched), change the audit file name `stage3_01_uv_unwrapped.obj`, create the character folder, delete the old path, rewire nodes 2/3, run Blender, ComfyUI, or the workflow.
7. Validate the three `.py` files (`paint/stage2_uv.py`, `node_paint_stages.py`, `paint_2x_blender.py`) with `py_compile` only. `py_compile` proves syntax only.
8. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what moved, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on all three `.py` files.
- The workflow 03 JSON parses; node 8 exists with the right type, title, position, and one link from stage 1.
- Node 1 and its links are unchanged.
- The persistent JSON is written with the exact name `<character_name>_paint_triangles.json` in the character folder, containing the same data as `uv_dump`.
- The old `paint_from_2x_views` still returns the same values (delegation only).

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If `py_compile` fails, stop.
- If the workflow JSON does not parse, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Created `paint/stage2_uv.py` with `extract_uv_triangles`, including persistent `<character_name>_paint_triangles.json` output and unchanged Blender UV arguments.
- Appended `TacticsPaintStage2UV` to `node_paint_stages.py` and registered it in `__init__.py`.
- Delegated step 3.2 in `paint_from_2x_views` to `extract_uv_triangles`; the existing bounds/data path and final cleanup remain intact.
- Added workflow 03 node id 8, link ID 4 from stage-1 output 0 to stage-2 `views_2x_dir`, `last_node_id=8`, and `last_link_id=4`.
- `py_compile` output: no errors for `paint/stage2_uv.py`, `node_paint_stages.py`, and `paint_2x_blender.py`.
- Workflow 03 JSON parsed successfully; node 8 type/title/position/size and link 4 passed read-only verification.


## REVIEW (Muse, 09/12/2026) — FAILED, one error

The task is NOT approved. Do NOT redo the whole task. Fix only this one error, in `paint_2x_blender.py` only, then move this task back to `tasks\review\`.

Error: the `finally:` block at the end of `paint_from_2x_views` deletes `uv_obj`, `uv_dump` and `cfg_file`, but those three variables are only assigned AFTER `extract_uv_triangles` returns (lines 64-66). If `extract_uv_triangles` raises (Blender fails, or `uv_dump` is missing), the `finally:` raises `NameError: name 'uv_obj' is not defined`, which masks the real `RuntimeError("Falha UV dump...")`, and the temp files created inside `extract_uv_triangles` are never deleted. In the original code the temp files were created before the `try:`, so the `finally:` could always delete them; the delegation broke that.

Fix (only this, nothing else):
1. Add the line `uv_obj = uv_dump = cfg_file = None` immediately before the `try:` line in `paint_from_2x_views`, with one-tab indent.
2. In the `finally:` block, change `if os.path.exists(p):` to `if p is not None and os.path.exists(p):`.
3. Validate `paint_2x_blender.py` with `py_compile` only. Do not change any other file. Do not change the happy-path behavior.
