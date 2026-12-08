=== TASK (DIAGNOSTIC, RESOLVER-COOKIE): Find why stage0_02 is a cookie when stage0_01 is clean ===

Objective: diagnose only, do not change material assignment yet. `stage0_01_clusters_raw.obj` is clean, `stage0_02_materials_resolved.obj` is speckled with brown leather on skin and clothes. The report `J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix\stage0_03_materials_report.json` shows: MAT_01_GingerHair zone lower_body, MAT_02_PeachSkin only 4114 faces, MAT_03_LeatherPants 94069 faces, MAT_04_LeatherBelt zone head, MAT_06_UpperClothes zone legs, MAT_07_Unassigned 3 faces, 138 clusters total. Clusters 97, 108, 129 remained unassigned with distances 0.436, 0.376, 0.373.

Allowed files to read only:
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix\stage0_03_materials_report.json`

Read plan: read `manifest_resolver.py` lines 1 to 120, pause `Start-Sleep -Seconds 8`, read lines 600 to 692. Do not pause after the diagnostic.

Exact requirement: write the answer in the task output, do not edit any code file. Answer: (1) which clusters went to LeatherPants / MedievalLeather that should be skin or clothes, by mean_rgb and centroid, (2) why the anatomical zones are wrong (GingerHair lower_body, LeatherBelt head, UpperClothes legs), (3) whether the unassigned clusters 97, 108, 129 became MAT_07_Unassigned or were assigned to another material, and (4) the one exact code fix to make next, with file and line. Validate nothing with py_compile, this task is diagnostic only.
=== TASK END ===
