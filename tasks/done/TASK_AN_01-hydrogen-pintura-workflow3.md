# TASK_AN_01-hydrogen-pintura-workflow3

## Objective
Deep analysis of the workflow 3 painting stage in TacticsPVP_Art. Find the root cause, proven in code, of each problem below, and propose a correction with cost. Analysis only: do not edit any file. The result returns to Muse for review.

## Allowed Files
- Read only: the painting pipeline code under `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\`
- Read only: audit outputs of the 2026-12-13 run under `J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_paint\`
- Read only: `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\` (paint outputs of 2026-12-13)
- Write only: this task file, appending the RESULT section, then move it to `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files
- Any edit to pipeline code, configuration, or character files
- Any file outside the allowed list

## Exact Requirements
For each problem, deliver: root cause proven in code with file and line evidence, and a proposed correction with cost.

1. Dark albedo: views already come dark and AO darkens further; the weight of each is unmeasured.
2. Blurred side: projection uses front and back views only; the side is fill. Confirm whether a side view is missing or the blend weight is wrong.
3. Fragmented UV islands: origin of the fragmentation not located.
4. Leak between neighbouring parts, three cases of the same leak: eye projected from the front view sticking into the hair with a hard edge; orange ponytail projected onto the back of the shirt; colour stains on the arm and sleeve. Find the single cause, not one fix per stain.
5. Head resolution in the atlas: face pixelated in close-up, island too small for the part that matters most. Confirm the island area and propose how to give the head more atlas area.

Context already fixed by other tasks, do not re-propose: export deletes old files before writing (task 82, done); island border dilation (task 83); AO out of the albedo (task 84); ID map separating materials (task 85).

## Success Criteria
- Each of the five problems has a root cause with file and line evidence, or an explicit statement that the cause was not found in code, with what was checked.
- Each correction proposal states what changes, in which file, and the cost.
- No file edited except this task file.

## Stop Criteria
- Stop and report if a needed file is not in the allowed list.
- Stop and report if the audit outputs of the 2026-12-13 run are missing.

## RESULT

### 1. Dark albedo
- **Root Cause & Measured Weights**:
  1. **Already-dark input views (`stage1_views.py:48-96`, `stage1_01_front.png`, `stage1_02_back.png`)**: The 2X views sliced from `Concept_Full_Lutador_F.png` enter the pipeline with foreground mean luma **`88.23 / 255`** (front) and **`74.81 / 255`** (back) — vs `Concept_Full_Lutador_F.png` foreground `87.60` (front) / `75.52` (back). This low baseline comes from baked concept shading (cream tunic `170.58` front / `149.45` back; skin `157.86` front / `154.76` back) plus ~53% dark lower-body garments (`lower(3)` = `30.45` front / `32.53` back), yielding `stage3_02_front_back_raw.png` mean luma **`85.14 / 255`** on `valid` (`802,315` px).
  2. **`_delight_albedo` darkens skin, shirt, and back hair (`stage3_parsing.py:12-21`)**: Line 18 computes a single global `target_L = float(np.percentile(L[alpha], 62))` across the entire silhouette (`L_p62 = 120` front, `79` back because >53% of pixels are pitch-black pants/dark boots). Consequently, `_delight_albedo` only raises total foreground mean slightly (`+4.91` front, `+4.24` back) by washing out the black pants (`30.45 -> 47.20`), while **actively darkening** the bright albedo parts:
     - Cream tunic (`upper(2)`): `170.58 -> 157.50` (**`-7.7%`**) front; `149.45 -> 136.75` (**`-8.5%`**) back.
     - Skin (`skin(0)`): `157.86 -> 150.02` (**`-5.0%`**) front; `154.76 -> 145.02` (**`-6.3%`**) back.
     - Back hair (`hair(1)`): `73.94 -> 69.36` (**`-6.2%`**).
  3. **`bilateralFilter` (`stage5_finish.py:173`)**: Negligible brightness change (`85.14 -> 85.13`, `< 0.02%`).
  4. **AO multiplication on mismatched UVs (`stage5_finish.py:177-186`, `stage2_uv.py:11-12`)**: Line 183 multiplies by `0.78 + 0.22 * ao_gray`, dropping `valid` luma from `85.13` to **`80.29`** (**`-5.69%`**, `-4.84` luma) and non-empty island luma from `84.80` to **`79.81`** (**`-5.89%`**, `-4.99` luma). Furthermore, `stage2_uv.py:11-12` passes `Lutador_F_autofix_ao_bake.png` (baked on `Lutador_F_autofix.obj`'s old 1,061-island UV layout, `99.93%` overlap) into `stage5_finish.py`, which applies it to `stage3_01_uv_unwrapped.obj`'s completely different 249-island UV layout (`89.40%` overlap): **`153,581` UV texels (`10.60%` of the `1,449,008` UV island pixels) hit `ao == 0` black gutter**, taking the full **`-22.0%` (`* 0.78`)** darkening hit in random blotches, while the remaining `89.40%` (`mean * 0.9651`, `-3.49%`) get misaligned shadows.
- **Proposed Correction** *(not re-proposing Task 84's AO removal from albedo)*:
  - In `stage3_parsing.py:12-21` (`_delight_albedo`), replace the global `np.percentile(L[alpha], 62)` target with per-semantic-group target luminance (running `_delight_albedo` after `_run_segformer_parsing` or lifting shadows only where `blur_L < region_p80`, clamping `corr >= 0` or normalizing per material class so dark pants never pull down skin/tunic), and optionally apply an albedo brightness/exposure lift on the input views before projection.
  - **Cost**: Low (~25–35 lines changed in `stage3_parsing.py`, < 50 ms CPU overhead, zero extra models or Blender passes).

### 2. Blurred side
- **Root Cause**: **Both** a missing side view in Stage 1 **and** broken side-projection/blend-weight logic in Stage 4:
  1. **Side view is discarded (`stage1_views.py:21-26, 53-56, 104-108`)**: Although `J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\` contains `Concept_Full_Lutador_F.png` (3 columns: Front, Side, Back), `02_Side_Lutador_F.png`, `input_left_2x.png`, and `input_right_2x.png`, `slice_and_upscale_views` only checks/copies `("front", "back")` when given a directory (`stage1_views.py:21-25`) and only crops column 0 (`front`) and column 2 (`back`) when slicing a 3-column sheet (`stage1_views.py:53-56`), discarding the middle column (`side`). Thus `prepare_2x_views` (`stage1_views.py:104-108`) sets `available_views = ["front", "back"]` (confirmed by `sem_maps.npz` `provenance: ["back", "front"]`, `_audit_paint\stage1_01_front.png`, `_audit_paint\stage1_02_back.png`, and `_audit_paint\stage3_02_front_back_raw.png`).
  2. **Side becomes `KDTree` fill (`stage4_project.py:169-171, 252, 266`; `stage5_finish.py:115-136`)**: Without `"side"`, `stage4_project.py:170` skips every triangle where `max(0, ±ny)**1.25 <= 0.12` (`|ny| <= 0.1834`) — **`11,418 / 71,844` triangles (`15.89%` of mesh, `15.83%` of 3D surface area, `14.45%` of UV area)**. Across lateral triangles (`|nx| > 0.7`, `26,498` tris = `36.88%` of mesh), **`17,631` tris (`66.54%`)** are unpainted in `raw` due to `w <= 0.12`, grazing occlusion, or silhouette miss, and `stage5_finish.py:115-136` fills them via 3D `KDTree` (`k=6`) IDW from the front/back edges, producing blurred streaks.
  3. **Existing `"side"` path is also broken (`stage4_project.py:173, 253-265`)**: `side_coord_fn` defined at lines 256–264 is **never called** — line 265 passes `lambda *v: ((v[1] - by0) / bd, (bz1 - v[2]) / bh)` (which maps mesh depth `bd` across the full foreground width `vw`), uses `abs(v[0]) ** 2` (high falloff, dropping `|nx| <= 0.346` at `w <= 0.12` and reusing one profile for both `+X` and `-X` sides), and line 173 skips `hand`/`arm` materials on `"side"`.
- **Proposed Correction**:
  - Update `stage1_views.py:21-26, 53-56, 104-116` to slice/copy `"side"` (middle column of 3-column sheet or `02_Side_*`, and support `"left"`/`"right"` from `input_left_2x.png` / `input_right_2x.png`).
  - Update `stage4_project.py:253-265` to project `"left"`/`"right"` (or `"side"` fallback) with aspect-consistent silhouette coordinates matching the foreground bbox, adjust side weight exponent from `abs(nx)**2` to `abs(nx)**1.25` (matching front/back), and suppress A-pose arm/ponytail silhouette occlusion on side torso projection.
  - **Cost**: Medium (~40–70 lines across `stage1_views.py` and `stage4_project.py`; +1–2 views adds ~2–4 s runtime in SegFormer + z-buffer projection).

### 3. Fragmented UV islands
- **Root Cause & What Was Checked**:
  - Checked all files in `paint/` (`stage2_uv.py:1-29`, `stage5_finish.py:13-63`) and the OBJ/JSON/NPZ outputs:
    - `stage5_finish.py:13-43` does **not** cause the fragmentation: its `uv_texel` union-find yields **`249` islands**, identical to the exact `vt`-index connected components in `stage3_01_uv_unwrapped.obj` (`vt = 42,903`, `faces = 35,922`, `tris = 71,844`).
    - By 3D vertex coordinates, the mesh in `stage3_01_uv_unwrapped.obj` / `Lutador_F_paint_triangles.json` is **1 single connected 3D component**, yet its UV map is split into **`249` UV islands**: **`136` islands `<= 10` faces**, **`184` islands `<= 50` faces**, **`89` islands `< 100 px²`**, with only **`33.69%` UV area utilization** (`34.55%` rasterized = `1,449,008 / 4,194,304` px) and **`106` empty islands** (`129,670` px) receiving zero projected pixels.
    - `Lutador_F_autofix.obj` originally had `1,061` UV islands (`vt = 44,711`, `50.84%` UV area), and `stage2_uv.py:14` invokes Blender with an external `paint_script` (`subprocess.run([blender_exe, ..., "-P", paint_script, "--", cfg_file])`) that re-unwraps the mesh into `stage3_01_uv_unwrapped.obj` (`vt = 42,903`, `249` islands).
  - **Code gap (outside Allowed Files)**: `paint_script` (passed to `stage2_uv.py:3, 14`) is located outside `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\`, so the exact Blender unwrap operator and angle-limit/margin parameters inside `paint_script` (characteristic of `bpy.ops.uv.smart_project` with a restrictive angle limit on a 35,922-quad organic mesh) could not be read under the Allowed Files constraint.
- **Proposed Correction**:
  - In the Blender unwrap script `paint_script` invoked by `stage2_uv.py:14`, replace angle-threshold-only `smart_project` with seam-guided conformal/ABF unwrap (`bpy.ops.uv.unwrap`) along material boundaries and major limb/torso loops (or relax angle limit + merge/re-pack micro-islands `<= 50` faces into adjacent 3D neighbors before packing).
  - **Cost**: Medium-High (~50–100 lines in `paint_script` outside `paint/`; ~1–3 s in Blender; requires inspecting `paint_script` before editing).

### 4. Leak between neighbouring parts (single cause for all three cases)
- **Single Root Cause**: **Loss of per-part material identity in `stage3_01_uv_unwrapped.obj` (`usemtl MAT_White` on all `71,844` triangles), combined with `stage4_project.py:227-232` and `stage5_finish.py:46-54, 119-136` relying on `mat_grp` (checking only hair vs non-hair) while `stage5_finish.py` flood-fills unpainted gaps across multi-part UV islands.**
  - In `stage3_01_uv_unwrapped.obj`, every triangle uses `MAT_White`, so `_parse_obj_tri_material_groups` (`stage4_project.py:8-29, 86`) returns `tri_mat_group = [0]*71844`, `ordered_materials = ['MAT_White']`, and `hair_material_ids = set()` (`stage4_project.py:87-90`).
  - In `stage4_project.py:227-232`: `if mat_grp in hair_material_ids:` never runs; instead `elif mat_grp >= 0:` runs on **all** triangles (including hair!), blocking `patch_sem == 1` everywhere while letting `patch_sem != 1` (skin/eye `0`, upper clothes `2`, lower clothes `3`) project onto any unoccluded triangle — with **zero** separation between `skin (0)`, `upper_clothes (2)`, and `lower_clothes (3)`.
  - In `stage5_finish.py:46-54, 115-161`: `island_mat_grp[iid]` and `atlas_mat_grp` are `0` everywhere (`Lutador_F_paint_idmap2k.png` is solid red), making `same_mat = painted & (atlas_mat_grp == island_mat)` (`stage5_finish.py:120`) a complete no-op. Because UV islands straddle neighbouring parts, `stage5_finish.py` `KDTree` fills projection/occlusion holes across part boundaries:
    1. *Eye sticking into hair with a hard edge (`iid=29`, `iid=54`)*: `stage4_project.py:230` blocks `patch_sem == 1` on the hair side of `iid=29` (`16,544` px left unpainted) while projecting `patch_sem == 0` (face + eye, `6,443` px) right up to / onto hair-adjacent triangles (`x=0.056`); `stage5_finish.py:124-133` then propagates the dark eye/lash border into the unpainted hair up to the hard semantic mask cut.
    2. *Orange ponytail on back of shirt (`iid=44`)*: `stage4_project.py:230` + `body_hair_mask_img` (`7x7` dilation, L99-100) blocks the ponytail center (`42,871` px unpainted on `iid=44`), while SegFormer (`stage3_parsing.py:38-45`) misclassifies `8,449` ponytail-edge pixels as `sem == 2` (`774` as `0`), projecting **`1,103` orange ponytail pixels** directly onto back-of-shirt triangles in `raw`; `stage5_finish.py:124-133` then floods the `42,871`-px shirt hole from those `1,103` leaked orange pixels (**`1,103 -> 10,465` orange px** in `stage4_01_3d_seam_closed.png`).
    3. *Colour stains on arm and sleeve (`iid=22, 23, 109, 115, 127, 129`)*: without `skin (0)` vs `upper_clothes (2)` vs `glove (3)` separation in `stage4_project.py:227-232` and with `35%` of arm/sleeve triangles (`3,567 / 10,133`) falling outside the 2D silhouette, cuff/border/hair/skin pixels project across arm/sleeve boundaries in `raw` (`563` stain px on `iid=22` arm/sleeve, `353` orange + `276` cream on `iid=109` arm, `561` skin px on `iid=23` sleeve) and `stage5_finish.py:124-133` smears them across the large unpainted gaps (`iid=115`: `492 -> 4,997` px; `iid=129`: `375 -> 7,807` px).
- **Proposed Correction** *(not re-proposing Task 85's ID map material separation)*:
  - Building on Task 85's per-triangle materials, update `stage4_project.py:87-90, 227-232` to enforce a **full material-to-semantic-class filter** (mapping skin -> `{0}`, hair -> `{1}`, upper_clothes -> `{2}`, pants/belt/boots/gloves -> `{3}` — not hair-only), erode foreground alpha/semantic borders by 3–5 px to reject silhouette-edge bleed, and widen `body_hair_mask_img` (`stage4_project.py:100`) on the back view so misclassified ponytail fringes cannot project onto `upper_clothes`.
  - Update `stage5_finish.py:46-54, 119-136` to filter `KDTree` neighbors by **per-texel/per-triangle material** (`tri_mat_group`) rather than a single majority `island_mat_grp[iid]` per island, preventing leaks inside multi-material UV islands.
  - **Cost**: Low-Medium (~40–60 lines across `stage4_project.py` and `stage5_finish.py`, < 0.5 s runtime impact).

### 5. Head resolution in the atlas
- **Confirmed Island Area (measured in `Lutador_F_paint_triangles.json`, `stage3_01_uv_unwrapped.obj`, `project_state.npz`)**:
  - Total 2048x2048 atlas = `4,194,304` px; rasterized UV area across all 249 islands = `1,449,008` px (`34.55%` of atlas; `33.69%` exact UV sum).
  - **Head + hair (`z >= 1.15`, `9,213 / 71,844` tris = `12.82%` of tris)**: occupies **`12.66%` of 3D surface area** and **`12.68%` of used UV area** (`179,135` px² = **`4.27%` of the 2048x2048 atlas**). This confirms uniform 1:1 3D-to-UV texel density with zero priority given to the head.
  - **Face-containing islands (`[29, 43, 46, 53, 54, 58, 62]`)**: occupy **`28,955` px total (`0.690%` of the 2048x2048 atlas**, `2.00%` of used UV area), with only `10,485` px painted in `raw`. The main face+hair island `iid=29` spans a `166x199` px bounding box (`22,987` px = **`0.548%` of atlas**), of which only **`6,443` px (`0.154%` of atlas**, ~`80x80` px equivalent) are painted face pixels.
- **Proposed Correction**:
  - In `paint_script` (invoked by `stage2_uv.py:14`), unwrap the face/head into one contiguous island (eliminating the `iid=29/43/54` splits) and **scale head/face UV islands by 2.5x–3.5x linear (6x–12x area)** relative to body/legs before packing with `bpy.ops.uv.pack_islands(..., scale=False)` — reclaiming part of the `65.45%` unused empty atlas space (and optionally downscaling lower legs/back boots by ~0.75x). `stage4_project.py` (`RES = 2048`) and `stage5_finish.py` consume any UV layout automatically without code changes (and a ~250x250 px face island matches the ~200x230 px face resolution in `stage1_01_front.png`).
  - **Cost**: Low-Medium (~25–40 lines in `paint_script` outside `paint/`; zero added runtime in `stage4_project.py`/`stage5_finish.py`; requires inspecting `paint_script` and re-baking any UV-dependent maps).
