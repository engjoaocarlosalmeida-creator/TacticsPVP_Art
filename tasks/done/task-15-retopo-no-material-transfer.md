# Task 15 — Retopo: no material transfer on white mesh (Phase A)

## Objective
`mesh_retopo.py` currently transfers native materials from the high-poly mesh via BVH. The input is now a white mesh with no materials to transfer. Remove the material transfer, keep the geometry retopo exactly as is.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\mesh_retopo.py` ONLY.

## Forbidden Files
- All other files.

## Exact Requirements
1. Read the file once, in 3 parts only: lines 1-120, 121-240, 241-302. Wait 8 seconds between reads (`Start-Sleep -Seconds 8`) only if another large read follows. Do NOT re-read after editing.
2. Remove the BVH material-transfer fallback (`fallback_wide`, `fallback_raw`, material counting, material-collapse `RuntimeError`, isolated-face material cleanup) that assumes source materials exist.
3. Keep: InstantMeshes call (`-f 9000 -c 20 -S 2`), alignment bbox diagnostic (5% of height), `remove_doubles(threshold=0.00035)`, geometry export/import with `NEGATIVE_Z` / `Y`.
4. The returned dict must keep `poly_count`, `quad_count`, `tri_count`, `obj`, `highpoly_source`. Set `material_count` to 1 (single white material) if the key exists; do NOT invent material names.
5. Log one line: `[STAGE 2.2] Retopo done, white mesh, no material transfer`, with `flush=True`.

## Success Criteria
- `py_compile` with the venv Python returns 0 errors.
- No `fallback_raw`, `fallback_wide`, or material-collapse error remains in the file.
- Geometry logic (InstantMeshes, alignment check, `remove_doubles`) unchanged.

## Stop Criteria
- Stop after `py_compile` passes. Do NOT run Blender, do NOT wait for IDE diagnostics.
- Move this task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`.
- If `py_compile` fails, stop and report. If a 429 occurs, wait 30 seconds and resume from the last completed step.
