# Task 45 — Stage 6: export the UV-unwrapped mesh, not the flow-2 mesh (`node_paint_stages.py` + workflow 03)

## Objective

Fix the random-looking paint: the atlas is painted in the Smart Project UV space (stage 2 re-unwrap), but stage 6 exports the flow-2 mesh (`Lutador_F_autofix.obj`), whose UVs are completely different (0 shared UV coordinates out of 44710). The texture does not match the mesh UVs, so every triangle samples a random part of the atlas. Wire stage 2's `uv_obj` output (the unwrapped OBJ, `stage3_01_uv_unwrapped.obj`) into stage 6 and use it as the export mesh. Do not change any other file. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (edit stage 6 only)
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\03_Workflow_3D_Pintura_2K.json` (add one link only)

Do not edit any other file. Do not edit the Blender script, stage 2, stage 4, or stage 5. This task changes one input and one mesh source only.

## Exact Requirements

Indentation: `node_paint_stages.py` uses 4 spaces per indent level. Match the existing indentation exactly in every patch.

Line numbers below are as read on 09/12/2026. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given line, search for the exact snippet; if the snippet differs, STOP and report.

1. Read `node_paint_stages.py` lines 169–196 (28 lines, stage 6 class header, `INPUT_TYPES`, and the start of `run_stage6` up to the `active_mesh` check). Maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1 to 60 lines and 8 seconds after a read of 61 to 120 lines, only when another large read follows; no pacing before or after the final edit and validation.
2. In `TacticsPaintStage6Export.INPUT_TYPES`, append one new required input AFTER `clean_obj_path` (line 176), so it becomes input index 3 and the existing indices do not shift:
   	            "uv_obj": ("STRING", {"default": ""}),
   The `required` dict then reads `atlas_final_png`, `idmap_png`, `clean_obj_path`, `uv_obj`, in that order.
3. Change the `run_stage6` signature (line 185) from:
   	def run_stage6(self, atlas_final_png, idmap_png, clean_obj_path):
   to:
   	def run_stage6(self, atlas_final_png, idmap_png, clean_obj_path, uv_obj):
4. Change the `active_mesh` line (line 194) from:
   	active_mesh = os.path.join(character_dir, os.path.basename(mesh_path))
   to:
   	active_mesh = uv_obj if uv_obj else os.path.join(character_dir, os.path.basename(mesh_path))
   Do NOT change how `character_name` and `character_dir` are derived — they still come from `clean_obj_path` (lines 186–193). Do NOT change the `os.path.isfile(active_mesh)` check, the `export_painted` call, or the preview-mesh code. When `uv_obj` is empty the old behavior (flow-2 mesh) is kept; when it is set the unwrapped mesh is exported.
5. Workflow 03 JSON: add one link and one input entry, nothing else.
   - Add link `[19, 8, 1, 12, 3, "STRING"]` (node 8 output 1 `uv_obj` to node 12 input 3 `uv_obj`). Fan-out is allowed: node 8 output 1 already feeds stage 4 on link 8.
   - Node 8 `uv_obj` output `links` list: change `[8]` to `[8, 19]`.
   - Node 12 `inputs`: append as the 4th entry (index 3), mirroring the existing linked STRING entries: `{"localized_name": "uv_obj", "name": "uv_obj", "type": "STRING", "widget": {"name": "uv_obj"}, "link": 19}`.
   - Set `last_link_id` to 19. Keep `last_node_id` at 16. Do NOT change any other node, link, input, or widget value.
   - Validate the JSON by loading it with python's `json` module (parse only, run nothing).
6. Do NOT: change the Blender export call, change the `.mtl` content, change the zip contents, change the report lines, run Blender, ComfyUI, or the workflow.
7. Validate `node_paint_stages.py` with `py_compile` only, using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`. `py_compile` proves syntax only. Validate the workflow JSON by parsing it.
8. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what changed, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on `node_paint_stages.py`.
- Stage 6 `INPUT_TYPES` has `uv_obj` as the 4th required input; `run_stage6` takes `uv_obj` and uses it as `active_mesh` when set, falling back to the flow-2 mesh when empty; `character_name` and `character_dir` still derive from `clean_obj_path`.
- The workflow 03 JSON parses; link 19 exists from node 8 output 1 to node 12 input 3; node 8 `uv_obj` links are `[8, 19]`; node 12 has the `uv_obj` input with link 19; `last_link_id` is 19; no other node, link, or widget changed.

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If `py_compile` fails, stop and do NOT move the task.
- If the workflow JSON does not parse, stop.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Added `uv_obj` as the 4th required input and updated `run_stage6` in `node_paint_stages.py` line 185 to accept it.
- Updated `active_mesh` in `node_paint_stages.py` line 194 to use `uv_obj` when set, with the existing flow-2 mesh fallback.
- Updated workflow 03 line 1 with link 19, node 8 output fan-out, node 12 input index 3, and `last_link_id` 19.
- `py_compile` output: exit code 0; no output.
- Workflow JSON parse: exit code 0; no output.
