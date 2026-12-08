# Task 17 — autofix_V01: auditable stage markers, white mesh (Phase A)

## Objective
Make `autofix_V01.py` auditable for the new white-mesh order: Stage 2.1 sanitize, Stage 2.2 retopo, Stage 2.3 UV. No material stats.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\autofix_V01.py` ONLY.

## Forbidden Files
- All other files.

## Exact Requirements
1. Read the file once, lines 1-53. Do NOT re-read after editing.
2. Keep the three calls in order: `sanitize_and_prepare_mesh(cfg)`, `retopologize_with_native_materials(...)`, `finalize_uv_bake_and_export(...)`.
3. Keep the existing `[STAGE 2.1]`, `[STAGE 2.2]`, `[STAGE 2.3]` prints with `flush=True`. Add one print after each stage, with `flush=True`: `[STAGE 2.1] Done`, `[STAGE 2.2] Done`, `[STAGE 2.3] Done`.
4. Remove any material count from the `stats` dict if present. Keep `faces_before`, `holes_filled`, `mean_edge_len`, `poly_count`, `quad_count`, `tri_count`.
5. Do NOT change `cfg` keys, timeout, or the exit code. Do NOT add material logic.

## Success Criteria
- `py_compile` with the venv Python returns 0 errors.
- All three stage markers print before and after their stage, with `flush=True`.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report. If a 429 occurs, wait 30 seconds and resume from the last completed step.
