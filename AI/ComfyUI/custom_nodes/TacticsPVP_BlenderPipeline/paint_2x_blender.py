import os, json, zipfile, subprocess, tempfile, numpy as np, cv2
from PIL import Image
from scipy.ndimage import distance_transform_edt

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
PAINT_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "paint_2x_views.py")

def _delight_albedo(rgb, alpha):
    # De-lighting suave em espaco LAB: neutraliza sombras projetadas (ex.: queixo no pescoco) preservando cores e desgaste
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    L = lab[:, :, 0]
    m = alpha.astype(np.float32)
    blur_L = cv2.GaussianBlur(L * m, (0, 0), 28.0) / np.maximum(cv2.GaussianBlur(m, (0, 0), 28.0), 1e-3)
    target_L = float(np.percentile(L[alpha], 62)) if np.any(alpha) else 140.0
    corr = np.clip(target_L - blur_L, -22.0, 38.0) * 0.55
    lab[:, :, 0] = np.clip(L + corr * m, 18.0, 245.0)
    return cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2RGB)

def _load_2x_view(path):
    im = Image.open(path).convert("RGBA")
    arr = np.array(im, dtype=np.uint8)
    alpha_channel = arr[:, :, 3]
    alpha = alpha_channel > 128
    rgb_clean = _delight_albedo(arr[:, :, :3], alpha)
    ys, xs = np.where(alpha)
    if len(ys) == 0:
        return rgb_clean, alpha_channel, (0.0, float(arr.shape.__getitem__(1)), 0.0, float(arr.shape.__getitem__(0)))
    return rgb_clean, alpha_channel, (float(xs.min()), float(xs.max()), float(ys.min()), float(ys.max()))

def slice_and_upscale_views(concept_sheet_path_or_dir, output_dir=None):
    """
    Slices a Concept_Full sheet (typically 3 views side-by-side: Front, Side/Left, Back) or processes
    an existing directory of views, upscales them 2x, derives 'front', 'back', 'left', 'right',
    and saves input_*_2x.png into output_dir. Returns output_dir.
    """
    if not concept_sheet_path_or_dir:
        return None
    
    # Determine if input is a directory or a concept sheet image file
    if os.path.isdir(concept_sheet_path_or_dir):
        src_dir = concept_sheet_path_or_dir
        out_dir = output_dir if output_dir else src_dir
        os.makedirs(out_dir, exist_ok=True)
        # Check if already has 2x views
        has_2x = all(os.path.exists(os.path.join(src_dir, f"input_{k}_2x.png")) for k in ("front", "back", "left", "right"))
        if has_2x and src_dir == out_dir:
            return src_dir
        # Otherwise copy/upscale from src_dir
        sheet_path = None
        for cand in ("Concept_Full.png", "concept_sheet.png"):
            cp = os.path.join(src_dir, cand)
            if os.path.exists(cp):
                sheet_path = cp
                break
        if not sheet_path:
            # Look for any png
            for f in os.listdir(src_dir):
                if f.lower().endswith(".png") and not f.startswith("input_"):
                    sheet_path = os.path.join(src_dir, f)
                    break
        if not sheet_path:
            return src_dir
    else:
        sheet_path = concept_sheet_path_or_dir
        default_hy = r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d"
        out_dir = output_dir if output_dir else (default_hy if os.path.isdir(default_hy) else os.path.dirname(sheet_path))
        os.makedirs(out_dir, exist_ok=True)

    if os.path.exists(sheet_path) and os.path.isfile(sheet_path):
        im = Image.open(sheet_path).convert("RGBA")
        w, h = im.size
        # Concept sheets typically have 3 columns (Front, Side, Back) or similar
        col_w = w // 3
        views_dict = {
            "front": im.crop((0, 0, col_w, h)),
            "left": im.crop((col_w, 0, 2 * col_w, h)),
            "back": im.crop((2 * col_w, 0, w, h)),
            "right": im.crop((col_w, 0, 2 * col_w, h)).transpose(Image.FLIP_LEFT_RIGHT)
        }
        for k, vimg in views_dict.items():
            arr_v = np.array(vimg.convert("RGBA"), dtype=np.uint8)
            border_pixels = np.concatenate([
                arr_v[0, :, :3],
                arr_v[-1, :, :3],
                arr_v[:, 0, :3],
                arr_v[:, -1, :3]
            ], axis=0)
            bg = np.median(border_pixels, axis=0)
            color_dist = np.sqrt(np.sum((arr_v[:, :, :3].astype(np.float32) - bg.astype(np.float32)) ** 2, axis=-1))
            alpha_mask = np.where(color_dist > 22.0, 255, 0).astype(np.uint8)
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
            alpha_mask = cv2.morphologyEx(alpha_mask, cv2.MORPH_CLOSE, kernel)
            alpha_mask = cv2.morphologyEx(alpha_mask, cv2.MORPH_OPEN, kernel)
            arr_v[:, :, 3] = alpha_mask
            vimg_rgba = Image.fromarray(arr_v, "RGBA")

            # 2X upscale using Lanczos
            uw, uh = vimg_rgba.width * 2, vimg_rgba.height * 2
            up_img = vimg_rgba.resize((uw, uh), Image.Resampling.LANCZOS)
            out_path = os.path.join(out_dir, f"input_{k}_2x.png")
            up_img.save(out_path)

    return out_dir


def paint_from_2x_views(mesh_path, views_2x_dir_or_sheet):
    views_2x_dir = slice_and_upscale_views(views_2x_dir_or_sheet)
    stem = os.path.splitext(mesh_path).__getitem__(0)
    tex_png = stem + "_albedo2k.png"
    out_obj = stem + "_painted2x.obj"
    out_mtl = stem + "_painted2x.mtl"
    out_zip = stem + "_mesh_pack.zip"
    uv_obj = tempfile.mktemp(suffix=".obj")
    uv_dump = tempfile.mktemp(suffix=".json")
    cfg_file = tempfile.mktemp(suffix=".json")
    try:
        json.dump({"input_mesh": mesh_path, "uv_obj": uv_obj, "dump_json": uv_dump, "apply_texture": False}, open(cfg_file, "w", encoding="utf-8"))
        r1 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", PAINT_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
        if r1.returncode != 0 or not os.path.exists(uv_dump):
            raise RuntimeError(f"Falha UV dump:\n{r1.stderr}\n{r1.stdout}")

        data = json.load(open(uv_dump, "r", encoding="utf-8"))
        b = data["bounds"]
        bx0, bx1 = b["min_x"], b["max_x"]
        by0, by1 = b["min_y"], b["max_y"]
        bz0, bz1 = b["min_z"], b["max_z"]
        bw = max(bx1 - bx0, 1e-4)
        bd = max(by1 - by0, 1e-4)
        bh = max(bz1 - bz0, 1e-4)
        arm_limit = 0.145 * bh

        views = {}
        for k in ("front", "back", "left", "right"):
            vp = os.path.join(views_2x_dir, f"input_{k}_2x.png")
            if not os.path.exists(vp):
                vp = os.path.join(views_2x_dir, f"input_{k}_nobg.png")
            views.__setitem__(k, _load_2x_view(vp))

        RES = 2048
        atlas = np.zeros((RES, RES, 3), dtype=np.float32)
        wsum = np.zeros((RES, RES, 1), dtype=np.float32)

        max_extent = max(bw, bd, bh)
        z_eps = 0.008 * max_extent

        def proj_view(vkey, weight_fn, coord_fn, depth_fn):
            img, alpha_img, (x0, x1, y0, y1) = views.__getitem__(vkey)
            vw, vh = max(x1 - x0, 1.0), max(y1 - y0, 1.0)
            img_h, img_w = img.shape[:2]

            # 1. Build orthographic Z-buffer for this view
            z_buf = np.full((img_h, img_w), np.inf, dtype=np.float32)
            for t in data["tris"]:
                v0, v1, v2 = t["vs"]
                d0 = depth_fn(v0[0], v0[1], v0[2])
                d1 = depth_fn(v1[0], v1[1], v1[2])
                d2 = depth_fn(v2[0], v2[1], v2[2])

                c0 = coord_fn(v0[0], v0[1], v0[2])
                c1 = coord_fn(v1[0], v1[1], v1[2])
                c2 = coord_fn(v2[0], v2[1], v2[2])

                p0 = np.array([x0 + c0[0] * vw, y0 + c0[1] * vh], dtype=np.float32)
                p1 = np.array([x0 + c1[0] * vw, y0 + c1[1] * vh], dtype=np.float32)
                p2 = np.array([x0 + c2[0] * vw, y0 + c2[1] * vh], dtype=np.float32)

                min_x = max(0, int(min(p0[0], p1[0], p2[0])) - 1)
                max_x = min(img_w - 1, int(max(p0[0], p1[0], p2[0])) + 1)
                min_y = max(0, int(min(p0[1], p1[1], p2[1])) - 1)
                max_y = min(img_h - 1, int(max(p0[1], p1[1], p2[1])) + 1)

                if max_x < min_x or max_y < min_y:
                    continue

                xs = np.arange(min_x, max_x + 1, dtype=np.float32)
                ys = np.arange(min_y, max_y + 1, dtype=np.float32)
                xx, yy = np.meshgrid(xs, ys)

                denom = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
                if abs(denom) < 1e-6:
                    continue

                w0 = ((p1[1] - p2[1]) * (xx - p2[0]) + (p2[0] - p1[0]) * (yy - p2[1])) / denom
                w1 = ((p2[1] - p0[1]) * (xx - p2[0]) + (p0[0] - p2[0]) * (yy - p2[1])) / denom
                w2 = 1.0 - w0 - w1

                mask = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
                if not np.any(mask):
                    continue

                z_pix = w0 * d0 + w1 * d1 + w2 * d2
                target_y = yy[mask].astype(np.int32)
                target_x = xx[mask].astype(np.int32)
                vals = z_pix[mask]
                np.minimum.at(z_buf, (target_y, target_x), vals)

            # 2. 3x3 minimum filter to prevent edge aliasing
            from scipy.ndimage import minimum_filter
            finite_mask = np.isfinite(z_buf)
            if np.any(finite_mask):
                max_val = np.max(z_buf[finite_mask]) + 1.0
                z_buf_filled_inf = np.where(finite_mask, z_buf, max_val)
                z_buf_filtered = minimum_filter(z_buf_filled_inf, size=3)
                z_buf_filtered = np.where(finite_mask, z_buf_filtered, np.inf)
            else:
                z_buf_filtered = z_buf

            # 3. Project triangles with occlusion test
            for t in data["tris"]:
                nx, ny, nz = t["n"]
                v0, v1, v2 = t["vs"]
                cx = (v0[0] + v1[0] + v2[0]) / 3.0
                w = float(weight_fn(nx, ny, nz, cx))
                if w <= 0.02:
                    continue

                u0, u1, u2 = t["us"]
                p0 = np.array([u0[0] * (RES - 1), (1.0 - u0[1]) * (RES - 1)], dtype=np.float32)
                p1 = np.array([u1[0] * (RES - 1), (1.0 - u1[1]) * (RES - 1)], dtype=np.float32)
                p2 = np.array([u2[0] * (RES - 1), (1.0 - u2[1]) * (RES - 1)], dtype=np.float32)

                px0, py0 = max(0, int(min(p0[0], p1[0], p2[0])) - 1), max(0, int(min(p0[1], p1[1], p2[1])) - 1)
                px1, py1 = min(RES - 1, int(max(p0[0], p1[0], p2[0])) + 1), min(RES - 1, int(max(p0[1], p1[1], p2[1])) + 1)
                if px1 <= px0 or py1 <= py0:
                    continue

                src = np.array([[x0 + coord_fn(v[0], v[1], v[2]).__getitem__(0) * vw, y0 + coord_fn(v[0], v[1], v[2]).__getitem__(1) * vh] for v in (v0, v1, v2)], dtype=np.float32)
                dst = np.array([[p0[0], p0[1]], [p1[0], p1[1]], [p2[0], p2[1]]], dtype=np.float32)

                patch_w = px1 - px0 + 1
                patch_h = py1 - py0 + 1
                M = cv2.getAffineTransform(src, dst - np.array([px0, py0], dtype=np.float32))
                patch = cv2.warpAffine(img, M, (patch_w, patch_h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                patch_alpha = cv2.warpAffine(alpha_img.astype(np.float32), M, (patch_w, patch_h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)

                xs = np.arange(px0, px1 + 1, dtype=np.float32)
                ys = np.arange(py0, py1 + 1, dtype=np.float32)
                xx, yy = np.meshgrid(xs, ys)

                denom = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
                if abs(denom) < 1e-6:
                    continue

                b0 = ((p1[1] - p2[1]) * (xx - p2[0]) + (p2[0] - p1[0]) * (yy - p2[1])) / denom
                b1 = ((p2[1] - p0[1]) * (xx - p2[0]) + (p0[0] - p2[0]) * (yy - p2[1])) / denom
                b2 = 1.0 - b0 - b1

                tri_mask = (b0 >= 0) & (b1 >= 0) & (b2 >= 0)
                if not np.any(tri_mask):
                    continue

                wx = b0 * v0[0] + b1 * v1[0] + b2 * v2[0]
                wy = b0 * v0[1] + b1 * v1[1] + b2 * v2[1]
                wz = b0 * v0[2] + b1 * v1[2] + b2 * v2[2]

                z_val = depth_fn(wx, wy, wz)
                uv_coords_res = coord_fn(wx, wy, wz)
                iv_x = np.clip(np.round(x0 + uv_coords_res[0] * vw).astype(np.int32), 0, img_w - 1)
                iv_y = np.clip(np.round(y0 + uv_coords_res[1] * vh).astype(np.int32), 0, img_h - 1)

                z_closest = z_buf_filtered[iv_y, iv_x]
                occluded = z_val > z_closest + z_eps
                m_bool = tri_mask & (~occluded) & (patch_alpha > 127.5)

                if not np.any(m_bool):
                    continue

                atlas[py0:py1 + 1, px0:px1 + 1][m_bool] += patch[m_bool].astype(np.float32) * w
                wsum[py0:py1 + 1, px0:px1 + 1][m_bool] += w

        proj_view("front", lambda nx, ny, nz, cx: max(0.0, -ny) ** 1.15 + (0.25 if ny <= 0.05 else 0.0), lambda x, y, z: ((x - bx0) / bw, (z - bz0) / bh), lambda x, y, z: y)
        proj_view("back", lambda nx, ny, nz, cx: max(0.0, ny) ** 1.15 + (0.25 if ny > 0.05 else 0.0), lambda x, y, z: ((bx1 - x) / bw, (z - bz0) / bh), lambda x, y, z: -y)
        proj_view("left", lambda nx, ny, nz, cx: max(0.0, -nx) ** 1.5 * 0.85, lambda x, y, z: ((by1 - y) / bd, (z - bz0) / bh), lambda x, y, z: x)
        proj_view("right", lambda nx, ny, nz, cx: max(0.0, nx) ** 1.5 * 0.85, lambda x, y, z: ((y - by0) / bd, (z - bz0) / bh), lambda x, y, z: -x)

        valid = wsum[:, :, 0] > 1e-4
        res_u8 = np.zeros((RES, RES, 3), dtype=np.uint8)
        res_u8[valid] = np.clip(atlas[valid] / wsum[valid], 0, 255).astype(np.uint8)
        if np.any(valid) and not np.all(valid):
            dist, (iy, ix) = distance_transform_edt(~valid, return_indices=True)
            bleed = (~valid) & (dist <= 64.0)
            res_u8[bleed] = res_u8[iy[bleed], ix[bleed]]
        Image.fromarray(res_u8, "RGB").save(tex_png)

        json.dump({"input_mesh": uv_obj, "tex_png": tex_png, "output_obj": out_obj, "apply_texture": True}, open(cfg_file, "w", encoding="utf-8"))
        r2 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", PAINT_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
        if r2.returncode != 0 or not os.path.exists(out_obj):
            raise RuntimeError(f"Falha ao exportar OBJ pintado:\n{r2.stderr}\n{r2.stdout}")

        if os.path.exists(out_mtl):
            mtl_txt = open(out_mtl, "r", encoding="utf-8", errors="replace").read()
            mtl_txt = mtl_txt.replace(tex_png, os.path.basename(tex_png)).replace(tex_png.replace("\\", "/"), os.path.basename(tex_png))
            open(out_mtl, "w", encoding="utf-8").write(mtl_txt)

        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            for fp in (out_obj, out_mtl, tex_png):
                if os.path.exists(fp):
                    zf.write(fp, arcname=os.path.basename(fp))

        return out_obj, f"Pintura 2K De-Lit Unlit + Pacote ZIP ok ({len(data['tris'])} tris)"
    finally:
        for p in (uv_obj, uv_dump, cfg_file):
            if os.path.exists(p):
                try: os.remove(p)
                except Exception: pass
