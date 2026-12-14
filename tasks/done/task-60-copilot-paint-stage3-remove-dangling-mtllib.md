# task-60-copilot-paint-stage3-remove-dangling-mtllib

**Executor:** Copilot
**Approved by:** João — YES (approved 10/12/2026, as part of the P1–P5 / AO / emissive fix plan)
**Status:** queued — awaiting Copilot watcher
**Correction (12/12/2026, confirmed by Muse on disk after Rocky's analysis):** the original version of this task targeted `paint\stage3_parsing.py`, but that file does not write any OBJ (zero occurrences of `mtllib`, `stage3_01`, `uv_unwrapped`). The audit OBJ is written by `paint\stage2_uv.py`, which copies the temporary Blender OBJ with `shutil.copy2` and no filtering, so the temporary `mtllib` line comes along. This corrected version targets `stage2_uv.py` only. Do NOT edit the Blender paint script: it is shared with stage 6 export, where materials are needed.

## Objective

Stop the audit UV mesh OBJ from carrying a dangling `mtllib` reference to a deleted temporary Blender material file.

## Context

`extract_uv_triangles` in `stage2_uv.py` runs Blender, which exports a temporary OBJ (`uv_obj`). Lines 17–18 then copy that temporary OBJ to the audit file:

```python
	stage3_obj = os.path.join(audit_dir, "stage3_01_uv_unwrapped.obj")
	shutil.copy2(uv_obj, stage3_obj)
```

The temporary OBJ contains a `mtllib tmp....mtl` line referencing a temporary Blender `.mtl` that is deleted by cleanup — the file exists nowhere on disk (problem P2 from the 10/12/2026 stage-3 analysis). The final painted OBJ is not affected (it has its own MTL, `MAT_White`), but the audit OBJ carries a broken reference.

## Allowed file (only this file)

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage2_uv.py`

Do not edit any other file. Do not edit `stage3_parsing.py`, the workflow JSON, the node file, or any Blender script. Do not edit any OBJ or MTL file on disk by hand.

## Requirements

1. Replace the `shutil.copy2(uv_obj, stage3_obj)` copy with a filtered copy: read the temporary OBJ and write the audit OBJ omitting every line whose stripped content starts with `mtllib ` (or equals `mtllib`). Every other line must be written unchanged, in the same order.
2. Do not modify the temporary OBJ (`uv_obj`) itself — downstream stages still read it. Only the audit copy (`stage3_obj`) is filtered.
3. Do not change the mesh geometry, the UVs, the vertex/face counts, or the output filename. Only the `mtllib` line is removed from the audit copy.
4. Keep the rest of `extract_uv_triangles` exactly as it is, including its return value. If `shutil` becomes unused after your change, leave the import as is — do not clean it up in this task.

## Validation

- Run `py_compile` on the edited file only. It must pass with rc=0.
- Do NOT run Blender, ComfyUI, or the workflow. Do NOT run IDE diagnostics.

## Rules

- One task, one file, one error. Do not invent or diagnose anything else.
- Anchor on the exact code text given above, not on line numbers. If a snippet is not found, search for it; if it differs, STOP and report the difference — do not guess.
- If this file does not contain the `shutil.copy2(uv_obj, stage3_obj)` copy, STOP and report — do not edit anything, and do not go edit another file.
- When done, move this task file to `review\`. Never move it to `done\` directly.
