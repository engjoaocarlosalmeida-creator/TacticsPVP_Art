# Task 18 — Workflow 02: white mesh, numbered nodes, no Baker/Paint (Phase A)

## Objective
Update `02_Workflow_3D_Malha_Base.json` so Flow 2 is: Shape (white mesh) -> AutoFix (sanitize / retopo / UV). Remove the Material Baker node and the Hunyuan Paint node from Flow 2. Painting moves to Flow 3. Nodes must be numbered and titled in order.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\user\default\workflows\02_Workflow_3D_Malha_Base.json` ONLY.

## Forbidden Files
- All other files. Do NOT touch Flow 1, Flow 3, or Flow 4.

## Exact Requirements
1. Read the JSON file once. Do NOT re-read after editing.
2. Remove the `TacticsMeshMaterialBaker` node and the Hunyuan3D Paint node from this workflow, and remove all links to/from them.
3. Connect the Hunyuan3D Shape output directly to the `TacticsBlenderAutoFix` `raw_obj_override` / mesh input.
4. Renumber and retitle the remaining nodes in order, e.g. `01 Shape`, `02 AutoFix`, `03 Inspect`, `04 SaveGLB`. Keep all other node settings (octree 384, steps 50, guidance 7.5, target_height_m 1.35, gender F, character_name Lutador_F) unchanged.
5. Validate with `python -m json.tool` on the file. It must parse with 0 errors.

## Success Criteria
- JSON parses with 0 errors.
- No Baker node and no Paint node remain in Flow 2.
- Shape -> AutoFix link exists. All other links are valid (no dangling link to a removed node).

## Stop Criteria
- Stop after JSON validation passes. Do NOT run ComfyUI, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If validation fails, stop and report. If a 429 occurs, wait 30 seconds and resume from the last completed step.
