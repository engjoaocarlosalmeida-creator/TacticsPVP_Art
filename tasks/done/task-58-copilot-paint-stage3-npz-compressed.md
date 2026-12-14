# task-58-copilot-paint-stage3-npz-compressed

**Executor:** Copilot
**Approved by:** João — YES (approved 10/12/2026, as part of the P1–P5 / AO / emissive fix plan)
**Status:** queued — awaiting Copilot watcher

## Objective

Save `sem_maps.npz` compressed in stage 3 of the paint pipeline, so the audit file is smaller and records that it holds only front/back.

## Context

Stage 3 (semantic parsing, SegFormer) writes `sem_maps.npz` with `np.savez` (uncompressed). The file is 4,129,272 bytes and holds only two keys, `front` and `back` (1792×1152 uint8 each, groups 0–3 and 255). Problem P5 from the 10/12/2026 stage-3 analysis: the npz has no compression and no record that only front/back exist.

## Allowed file (only this file)

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py`

Do not edit any other file. Do not edit the workflow JSON, the node file, or any Blender script.

## Requirements

1. In `stage3_parsing.py`, find the call that writes `sem_maps.npz` (currently `np.savez`).
2. Change it to `np.savez_compressed`, keeping the exact same keys (`front`, `back`) and the exact same array contents and dtypes. No other change to the data.
3. Do not change the output filename, the output folder, or anything else about the file.
4. Do not add, remove, or rename any other output.

## Validation

- Run `py_compile` on the edited file only. It must pass with rc=0.
- Do NOT run Blender, ComfyUI, or the workflow. Do NOT run IDE diagnostics.

## Rules

- One task, one file, one error. Do not invent or diagnose anything else.
- Anchor on the exact code text given, not on line numbers. If a snippet is not found, search for it; if it differs, STOP and report the difference — do not guess.
- If the file does not contain an `np.savez` call writing `sem_maps.npz`, STOP and report — do not edit anything.
- When done, move this task file to `review\`. Never move it to `done\` directly.
