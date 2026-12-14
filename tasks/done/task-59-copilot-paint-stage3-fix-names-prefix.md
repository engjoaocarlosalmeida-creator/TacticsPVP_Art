# task-59-copilot-paint-stage3-fix-names-prefix

**Executor:** Copilot
**Approved by:** João — YES (approved 10/12/2026, as part of the P1–P5 / AO / emissive fix plan)
**Status:** queued — awaiting Copilot watcher

## Objective

Fix the swapped output names in stage 3 of the paint pipeline, so stage 3 files carry the `stage3_` prefix and no dead name-mapping code remains.

## Context

Stage 3 (semantic parsing, SegFormer) currently writes its parsing images with a `stage2_` prefix (`stage2_01_front_parsing.png`, `stage2_02_back_parsing.png`), while the files named `stage3_01` and `stage3_02` are not from stage 3 at all (the `_01` is the stage-2 UV mesh, the `_02` is the stage-4 raw). Problem P1 from the 10/12/2026 stage-3 analysis. The `audit_names_map` in `stage3_parsing.py` is dead code and already uses the wrong prefix.

## Allowed file (only this file)

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py`

Do not edit any other file. Do not edit the workflow JSON, the node file, or any Blender script. Do not rename any file on disk.

## Requirements

1. In `stage3_parsing.py`, find where the front/back parsing PNG filenames are built and change the prefix from `stage2_` to `stage3_`, so the outputs become `stage3_01_front_parsing.png` and `stage3_02_back_parsing.png`. Keep the rest of each filename identical.
2. Find the `audit_names_map` definition and remove it entirely (it is dead code). If it is referenced anywhere else in this same file, remove those references too. Do not leave a broken reference.
3. Do not change what the images contain, their size, their format, or where they are written. Only the filenames and the dead map change.
4. Do not touch the `stage3_01_uv_unwrapped.obj` or `stage3_02_front_back_raw.png` naming — those files belong to other stages and are handled by separate tasks.

## Validation

- Run `py_compile` on the edited file only. It must pass with rc=0.
- Do NOT run Blender, ComfyUI, or the workflow. Do NOT run IDE diagnostics.

## Rules

- One task, one file, one error. Do not invent or diagnose anything else.
- Anchor on the exact code text given, not on line numbers. If a snippet is not found, search for it; if it differs, STOP and report the difference — do not guess.
- If `audit_names_map` is not present, or the parsing PNGs do not use a `stage2_` prefix, STOP and report — do not edit anything.
- When done, move this task file to `review\`. Never move it to `done\` directly.
