# Task 34: Persist the cluster-to-material map in the baker metadata JSON

## Prerequisite

Do not run this task before the flow-3 paint rerun has finished: task-29 (paint-axis fix) must be done, and a fresh paint rerun must have produced a correct `Lutador_F_autofix_albedo2k.png` and `Lutador_F_autofix_painted2x.obj` in `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\`. The edit itself does not depend on the paint files, but the result is only exercised against the fresh painted mesh. Run this task after task-33.

## Objective

Persist the cluster-to-material assignment in the baker metadata JSON. Today `bake_native_materials` builds `cluster_to_mat` (cluster id to material name) and uses it only to write the segmented OBJ; the metadata JSON it saves (`{c_name}_segmented_materials.json` after task-33, plus the `stage0_03_materials_report.json` audit copy) contains only `character_name`, `materials` and `cluster_count`. The segmented OBJ itself carries no UVs and no texture, so without the map the material assignment cannot be applied to the textured painted mesh later (rig / Godot handoff). The map must be saved.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_mesh_material_baker.py` (only this file)

## Exact Requirements

Read plan (smallest read that covers the edit, maximum 120 lines per read):

1. Read lines 147-155 (the `metadata_payload` dict).

Requirement:

1. Replace exactly this old snippet:
   ```python
           metadata_payload = {
               "character_name": c_name,
               "materials": resolved_materials,
               "cluster_count": len(cluster_stats)
           }
   ```
   with exactly this new snippet:
   ```python
           metadata_payload = {
               "character_name": c_name,
               "materials": resolved_materials,
               "cluster_count": len(cluster_stats),
               "cluster_materials": {
                   str(cluster_id): cluster_to_mat[cluster_id]
                   for cluster_id in sorted(cluster_to_mat)
               }
           }
   ```
2. Do NOT change any other key of the payload, the two JSON write sites (character folder and `stage0_03_materials_report.json`, which share this same dict), the OBJ/MTL writing, or the return statement.
3. Append a short RESULT section at the end of this task file stating the lines changed and the `py_compile` result.

## Success Criteria

- `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_mesh_material_baker.py` passes (py_compile proves syntax only, not correctness).
- The `metadata_payload` dict contains a `"cluster_materials"` key mapping every cluster id (as a string, sorted) to its material name.
- No other line in the file is changed.

## Stop Criteria

- If `py_compile` fails, stop. Do not run the baker, ComfyUI, or Blender. Do not edit any other file.
- On a 429 quota error, wait 30 seconds (or the retry delay if one is given) and resume from the last completed step after checking the disk.
- After validation passes, move this task file to `tasks\review\`. Never move it to `tasks\done\`.

## RESULT

- Lines changed: added `"cluster_materials"` to `metadata_payload`, mapping sorted cluster IDs to material names.
- `py_compile`: passed with no errors.
