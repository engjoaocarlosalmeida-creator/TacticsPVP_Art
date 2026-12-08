=== TASK (STAGE 6, E11): Fix blind nearest-neighbour role inheritance in core/manifest_resolver.py ===

Objective: fix E11 only. An `unassigned` cluster currently inherits the role of the nearest assigned cluster by centroid distance only, with no colour or distance check.

Allowed file: `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py`

Read plan (file has 692 lines): read 1 to 120, pause 8s, read 121 to 240. Do not pause after the last read or after edits. The E11 code is in lines 91 to 118.

Exact requirement: compute the nearest assigned distance. Only inherit the neighbour role if that distance is <= 0.20 in normalized centroid units. If it is farther, keep the role as `unassigned` and print a warning with the cluster id and the distance. Do not change any other logic.

Anti-stop: run in one continuous run, resume automatically from the last completed step, if 429 wait 30s and resume. Validate only with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`, 0 errors = finish. Do not wait for IDE diagnostics.
=== TASK END ===
