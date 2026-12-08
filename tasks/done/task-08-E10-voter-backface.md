=== TASK (STAGE 7, E10): Fix back-face comment vs degenerate-only culling in core/segformer_3d_voter.py ===

Objective: fix E10 only. The comment says back-face culling, but the code only removes degenerate triangles (`area2 != 0`). A face pointing away from the camera in a concave area can still vote wrong.

Allowed file: `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\segformer_3d_voter.py`

Read plan (file has 130 lines): read 1 to 120, pause 8s, read 121 to 130. Do not pause after the last read or after edits.

Exact requirement: in `vote_cluster_surface_roles`, after computing `visible_idx = np.flatnonzero(area2 != 0)`, also drop triangles whose 2D signed area is negative for that view (back-facing in screen space), so only front-facing, non-degenerate triangles reach the painter sort. Keep the painter sort by `tri_z` unchanged. Update the comment to say degenerate + back-facing removal.

Anti-stop: run in one continuous run, resume automatically from the last completed step, if 429 wait 30s and resume. Validate only with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`, 0 errors = finish. Do not wait for IDE diagnostics.
=== TASK END ===
