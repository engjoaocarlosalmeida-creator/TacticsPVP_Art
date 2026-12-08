=== TASK (STAGE 7, E9): Fix CSS4 colour matching for copper, peach and ginger in core/manifest_resolver.py ===

Objective: fix E9 only. Manifest colours depend on CSS4 names. `copper`, `peach` and `ginger` do not match as colours, only as fragments of other words, so those parts lose their colour.

Allowed file: `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py`

Read plan (file has 692 lines): read 1 to 120, pause 8s, read 121 to 240, pause 8s, read 241 to 360, pause 8s, read 361 to 480. Do not pause after the last read or after edits. The colour code is in lines 160 to 210 and 334 to 415, in both places.

Exact requirement: add a small explicit alias map, in both places, before the CSS4 lookup: `{"copper": "#B87333", "peach": "#FFDAB9", "ginger": "#B0653A"}`. Merge it into `color_lookup` so those three names match as whole words, exactly like CSS4 names. Do not change any other colour logic.

Anti-stop: run in one continuous run, resume automatically from the last completed step, if 429 wait 30s and resume. Validate only with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`, 0 errors = finish. Do not wait for IDE diagnostics.
=== TASK END ===
