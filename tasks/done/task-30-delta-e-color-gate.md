# Task 30: Add Delta E color gate to manifest_resolver.py (clusters with no good color match go to Unknown)

## Prerequisite

Do not run this task before the flow-3 paint rerun has finished: task-29 (paint-axis fix) must be done, and a fresh paint rerun must have produced a correct `Lutador_F_autofix_albedo2k.png` and `Lutador_F_autofix_painted2x.obj` in `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\`. The edit itself does not depend on the paint files, but the result is only exercised against the fresh painted mesh.

## Objective

Add a Delta E color gate to `resolve_cluster_materials` so a cluster whose best color match is too far away is assigned to an `Unknown` material instead of being forced into the nearest material. Today both branches of the function force every cluster into some material: the SegFormer-votes branch picks the nearest Lab profile with no threshold, and the color-only branch picks the argmin Delta E with no threshold. That forced assignment is the "cookie" defect: in the 08/12/2026 baker run on Lutador_F, `MAT_03_LeatherPants` swallowed 141,229 faces (53% of the mesh) and `MAT_06_UpperClothes` 106,421 faces (40%), while skin got only 1,071 faces.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py` (only this file)

## Exact Requirements

Read plan (smallest reads that cover the edits, maximum 120 lines per read; Start-Sleep 3 seconds after a read of 1-60 lines when another large read follows; no pacing before or after the final edit and validation):

1. Read lines 1-10 (import block, where the constant goes).
2. Read lines 231-262 (votes-branch assignment loop and the post-pass insertion point).
3. Read lines 611-632 (color-only-branch fallback loop and the post-pass insertion point).

Requirements:

1. After line 5 (`import numpy as np`), insert exactly this line (it becomes the new line 6; everything below shifts by +1):
   `DELTA_E_UNKNOWN_THRESHOLD = 25.0`
2. Votes branch (cluster_votes is not None): insert a post-pass immediately after the assignment loop, between the old lines 260 (`cluster_to_profile[cluster_id] = profile_index`) and 262 (`used_profiles = sorted(set(cluster_to_profile.values()))`). Anchor on this exact old snippet:
   ```
               cluster_to_profile[cluster_id] = profile_index

           used_profiles = sorted(set(cluster_to_profile.values()))
   ```
   Insert after the loop, before `used_profiles`, exactly this code (same indentation as the surrounding code, 8 spaces for the loop body level):
   ```python
           unknown_index = None
           gated_clusters = []
           for cluster_id in sorted(cluster_to_profile):
               assigned_index = cluster_to_profile[cluster_id]
               assigned_lab = profiles[assigned_index]["lab"]
               if assigned_lab is None:
                   continue
               cluster_lab = rgb_to_lab(np.asarray(
                   cluster_by_id[cluster_id]["mean_rgb"],
                   dtype=np.float32
               ))
               if float(np.linalg.norm(cluster_lab - assigned_lab)) > DELTA_E_UNKNOWN_THRESHOLD:
                   gated_clusters.append(cluster_id)
           if gated_clusters:
               unknown_index = len(profiles)
               profiles.append({
                   "source_noun": "Unknown",
                   "explicit_role": "",
                   "anatomical_zone": None,
                   "rig_behavior": None,
                   "description_context": "",
                   "noun_tokens": {"unknown"},
                   "mean_rgb": None,
                   "lab": None,
               })
               for cluster_id in gated_clusters:
                   cluster_to_profile[cluster_id] = unknown_index
   ```
   Note: clusters whose assigned profile has `lab` None (canonical profiles built from a role name) are NOT gated by this post-pass; leave their assignment unchanged.
3. Color-only branch (cluster_votes is None): insert a post-pass immediately after the fallback loop, between the old lines 630 and 632 (`cluster_to_material_name = {}`). Anchor on this exact old snippet:
   ```
               cluster_to_profile[cluster_row] = int(
                   eligible_profiles[np.argmin(delta_e[cluster_row, eligible_profiles])]
               )

       cluster_to_material_name = {}
   ```
   Insert before `cluster_to_material_name = {}`, exactly this code:
   ```python
       unknown_index = None
       gated_rows = []
       for cluster_row, profile_index in cluster_to_profile.items():
           if float(delta_e[cluster_row, profile_index]) > DELTA_E_UNKNOWN_THRESHOLD:
               gated_rows.append(cluster_row)
       if gated_rows:
           unknown_index = len(profiles)
           profiles.append({
               "source_noun": "Unknown",
               "mean_rgb": None,
               "description_context": "",
               "rig_behavior": None,
           })
           for cluster_row in gated_rows:
               cluster_to_profile[cluster_row] = unknown_index
           member_weights = np.asarray(
               [float(face_counts[row]) for row in gated_rows],
               dtype=np.float64
           )
           profiles[unknown_index]["mean_rgb"] = np.average(
               np.asarray(
                   [top_clusters[row]["mean_rgb"] for row in gated_rows],
                   dtype=np.float64
               ),
               axis=0,
               weights=member_weights
           ).tolist()
   ```
   Note: the unknown profile is appended ONLY when at least one cluster is gated; when nothing is gated, no `Unknown` material is created.
4. Do NOT change the Hungarian assignment, the cost-matrix weights (0.6 color + 0.2 shape + 0.2 area), the 0.20 nearest-role rule, the canonical-profile creation, or the existing `Unassigned` canonical path. Do NOT rename any existing material.
5. Append a short RESULT section at the end of this task file stating the lines changed and the `py_compile` result.

## Success Criteria

- `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py` passes (py_compile proves syntax only, not correctness).
- The file contains `DELTA_E_UNKNOWN_THRESHOLD = 25.0` exactly once.
- The file contains exactly two gate post-passes (one per branch) and the string `"Unknown"` as a `source_noun` in both.
- No other function signature, return value, or material name in the file is changed.

## Stop Criteria

- If `py_compile` fails, stop. Do not run the baker, ComfyUI, or Blender. Do not edit any other file.
- On a 429 quota error, wait 30 seconds (or the retry delay if one is given) and resume from the last completed step after checking the disk.
- After validation passes, move this task file to `tasks\review\`. Never move it to `tasks\done\`.

## RESULT

- Lines changed: added `DELTA_E_UNKNOWN_THRESHOLD = 25.0` after line 5; added the votes-branch gate post-pass after the cluster assignment loop; added the color-only gate post-pass after the fallback loop.
- `py_compile`: passed with no errors.
