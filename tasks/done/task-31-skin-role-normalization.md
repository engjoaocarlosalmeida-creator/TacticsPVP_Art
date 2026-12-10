# Task 31: Normalize arms_skin role to skin in manifest_resolver.py (one skin material for face + arms + legs)

## Prerequisite

Do not run this task before the flow-3 paint rerun has finished: task-29 (paint-axis fix) must be done, and a fresh paint rerun must have produced a correct `Lutador_F_autofix_albedo2k.png` and `Lutador_F_autofix_painted2x.obj` in `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\`. The edit itself does not depend on the paint files, but the result is only exercised against the fresh painted mesh. Run this task after task-30.

## Objective

Merge the `arms_skin` role into `skin` so face, arms and legs skin clusters resolve to the single skin material. Today `normalized_role` in `resolve_cluster_materials` maps `legs_skin` to `skin` but leaves `arms_skin` as its own role, so arm skin can split off into a separate material when no skin profile matches it first. The phase-4 rule is: skin is one material assembled from face + arms + legs.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py` (only this file)

## Exact Requirements

Read plan (smallest read that covers the edit, maximum 120 lines per read):

1. Read lines 45-52 (the `normalized_role` helper). Note: task-30 runs first and inserts one line after line 5, so these lines shift by +1 (they become lines 46-53). Anchor on the exact old snippet below, not only on the line numbers.

Requirement:

1. In `normalized_role` (inside `resolve_cluster_materials`), replace exactly this old snippet:
   ```python
           def normalized_role(role: object) -> str:
               role_name = "_".join(re.findall(r"[a-z0-9]+", str(role).casefold()))
               return "skin" if role_name == "legs_skin" else role_name
   ```
   with exactly this new snippet:
   ```python
           def normalized_role(role: object) -> str:
               role_name = "_".join(re.findall(r"[a-z0-9]+", str(role).casefold()))
               if role_name in ("legs_skin", "arms_skin"):
                   return "skin"
               return role_name
   ```
2. Do NOT change `profile_matches_role`, `role_zones`, the `hat` to `hair` rule, the 0.20 nearest-role rule, or anything in the color-only branch (cluster_votes is None): that branch already lets several clusters share one profile through the fallback at lines 616-630, so no change is needed there.
3. Do NOT change the Delta E gate added by task-30.
4. Append a short RESULT section at the end of this task file stating the lines changed and the `py_compile` result.

## Success Criteria

- `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py` passes (py_compile proves syntax only, not correctness).
- `normalized_role` returns `"skin"` for inputs `"skin"`, `"legs_skin"` and `"arms_skin"`, and returns every other role unchanged.
- No other line in the file is changed.

## Stop Criteria

- If `py_compile` fails, stop. Do not run the baker, ComfyUI, or Blender. Do not edit any other file.
- On a 429 quota error, wait 30 seconds (or the retry delay if one is given) and resume from the last completed step after checking the disk.
- After validation passes, move this task file to `tasks\review\`. Never move it to `tasks\done\`.

## RESULT

- Lines changed: normalized `legs_skin` and `arms_skin` to `skin` inside `normalized_role`.
- `py_compile`: passed with no errors.
