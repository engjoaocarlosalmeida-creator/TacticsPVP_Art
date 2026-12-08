=== TASK (FIX, COOKIE-COST): Weight colour over shape and area in the resolver cost ===

Objective: fix the cookie speckles only. Diagnosis from the real flow run (268,800 faces, 138 clusters, stage0_03_materials_report.json): MAT_05_MedievalLeather took 48,863 faces whose mean colour is light (166, 111, 71), skin and clothes, not dark leather (38, 15, 5); MAT_02_PeachSkin kept only 4,114 faces whose mean colour is dark brown (127, 54, 10), not skin (186, 137, 104). Cause: the assignment cost in `manifest_resolver.py` divides colour, shape and area equally by 3, so area and shape can beat colour. The fix is to weight colour highest and leave shape and area as tie-breakers only. Do not change zone naming, do not change the detail-profile masking, do not change `linear_sum_assignment`.

Allowed files:
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\core\manifest_resolver.py`

Read plan: read `manifest_resolver.py` lines 535 to 595 only. One read, no pause needed. Do not read other ranges.

Exact requirement: replace only the cost_matrix block (lines 589-593):
```
    cost_matrix = (
        normalized_color_cost
        + normalized_shape_cost[:, None]
        + area_alignment_cost
    ) / 3.0
```
with:
```
    cost_matrix = (
        0.6 * normalized_color_cost
        + 0.2 * normalized_shape_cost[:, None]
        + 0.2 * area_alignment_cost
    )
```
Weights sum to 1.0. Colour decides the assignment; shape and area only break ties. Do not change any other line. Do not change the weights to other values.

Anti-stop: run in one continuous run, resume automatically from the last completed step, if 429 wait 30s and resume. Validate only with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe` on the file, 0 errors = finish. Do not wait for IDE diagnostics.
=== TASK END ===
