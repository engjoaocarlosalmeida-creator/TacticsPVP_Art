=== TASK (STAGE 6, E5): Fix empty-profile centroid average in core/manifest_resolver.py ===

Objective: fix E5 only. In the second resolve path, `profile_centroids[profile_index] = np.average(cluster_centroids[rows], axis=0, weights=face_counts[rows])` fails when a profile has no clusters assigned (`rows` empty). The code is at line 632.

Allowed file: `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py`

Read plan (file has 692 lines, read only what this fix needs): read lines 1 to 120, pause `Start-Sleep -Seconds 8`, read lines 601 to 692. Do not read the middle of the file, do not pause after the last read or after edits.

Exact requirement: before the `np.average` call at line 632, if `len(rows) == 0`, leave `profile_centroids[profile_index]` as zeros and continue to the next profile. Do not call `np.average` on an empty array. Do not change any other logic.

Anti-stop: run in one continuous run, resume automatically from the last completed step, if 429 wait 30s and resume. Validate only with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`, 0 errors = finish. Do not wait for IDE diagnostics.
=== TASK END ===
