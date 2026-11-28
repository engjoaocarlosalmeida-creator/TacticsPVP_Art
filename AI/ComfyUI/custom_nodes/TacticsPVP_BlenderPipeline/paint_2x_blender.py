import os, json, zipfile, subprocess, tempfile, numpy as np, cv2
from PIL import Image
from scipy.ndimage import distance_transform_edt

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
PAINT_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "paint_2x_views.py")

def _load_2x_view(path):
    im = Image.open(path).convert("RGBA")
    arr = np.array(im, dtype=np.uint8)
    alpha = arr[:, :, 3] > 128
    ys, xs = np.where(alpha)
    if len(ys) == 0:
        return arr[:, :, :3], (0.0, float(arr.shape.__getitem__(1)), 0.0, float(arr.shape.__getitem__(0)))
    return arr[:, :, :3], (float(xs.min()), float(xs.max()), float(ys.min()), float(ys.max()))

def paint_from_2x_views(mesh_path, views_2x_dir):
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

        def proj_view(vkey, weight_fn, coord_fn):
            img, (x0, x1, y0, y1) = views.__getitem__(vkey)
            vw, vh = max(x1 - x0, 1.0), max(y1 - y0, 1.0)
            for t in data["tris"]:
                nx, ny, nz = t["n"]
                cx = sum(p.__getitem__(0) for p in t["vs"]) / 3.0
                w = float(weight_fn(nx, ny, nz, cx))
                if w <= 0.02:
                    continue
                src = np.array([[x0 + coord_fn(vx, vy, vz).__getitem__(0) * vw, y0 + coord_fn(vx, vy, vz).__getitem__(1) * vh] for vx, vy, vz in t["vs"]], dtype=np.float32)
                dst = np.array([[u * (RES - 1), (1.0 - v) * (RES - 1)] for u, v in t["us"]], dtype=np.float32)
                px0, py0 = max(0, int(dst[:, 0].min()) - 1), max(0, int(dst[:, 1].min()) - 1)
                px1, py1 = min(RES - 1, int(dst[:, 0].max()) + 1), min(RES - 1, int(dst[:, 1].max()) + 1)
                if px1 <= px0 or py1 <= py0:
                    continue
                M = cv2.getAffineTransform(src, dst - np.array([px0, py0], dtype=np.float32))
                patch = cv2.warpAffine(img, M, (px1 - px0 + 1, py1 - py0 + 1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                mask = np.zeros((py1 - py0 + 1, px1 - px0 + 1), dtype=np.uint8)
                cv2.fillConvexPoly(mask, np.round(dst - np.array([px0, py0])).astype(np.int32), 255)
                m_bool = mask > 0
                atlas[py0:py1 + 1, px0:px1 + 1][m_bool] += patch[m_bool].astype(np.float32) * w
                wsum[py0:py1 + 1, px0:px1 + 1][m_bool] += w

        proj_view("front", lambda nx, ny, nz, cx: max(0.0, -ny) ** 1.15 + (0.25 if ny <= 0.05 else 0.0), lambda x, y, z: ((x - bx0) / bw, (z - bz0) / bh))
        proj_view("back", lambda nx, ny, nz, cx: max(0.0, ny) ** 1.15 + (0.25 if ny > 0.05 else 0.0), lambda x, y, z: ((bx1 - x) / bw, (z - bz0) / bh))
        proj_view("left", lambda nx, ny, nz, cx: (max(0.0, -nx) ** 1.5 * 0.85) if cx < -arm_limit else 0.0, lambda x, y, z: ((by1 - y) / bd, (z - bz0) / bh))
        proj_view("right", lambda nx, ny, nz, cx: (max(0.0, nx) ** 1.5 * 0.85) if cx > arm_limit else 0.0, lambda x, y, z: ((y - by0) / bd, (z - bz0) / bh))

        valid = wsum[:, :, 0] > 1e-4
        res_u8 = np.zeros((RES, RES, 3), dtype=np.uint8)
        res_u8[valid] = np.clip(atlas[valid] / wsum[valid], 0, 255).astype(np.uint8)
        if np.any(valid) and not np.all(valid):
            dist, (iy, ix) = distance_transform_edt(~valid, return_indices=True)
            bleed = (~valid) & (dist <= 16.0)
            res_u8[bleed] = res_u8[iy[bleed], ix[bleed]]
        Image.fromarray(res_u8, "RGB").save(tex_png)

        json.dump({"input_mesh": uv_obj, "tex_png": tex_png, "output_obj": out_obj, "apply_texture": True}, open(cfg_file, "w", encoding="utf-8"))
        r2 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", PAINT_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
        if r2.returncode != 0 or not os.path.exists(out_obj):
            raise RuntimeError(f"Falha ao exportar OBJ pintado:\n{r2.stderr}\n{r2.stdout}")

        # Garantir referencia relativa limpa no .mtl e gerar pacote .zip
        if os.path.exists(out_mtl):
            mtl_txt = open(out_mtl, "r", encoding="utf-8", errors="replace").read()
            mtl_txt = mtl_txt.replace(tex_png, os.path.basename(tex_png)).replace(tex_png.replace("\\", "/"), os.path.basename(tex_png))
            open(out_mtl, "w", encoding="utf-8").write(mtl_txt)

        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            for fp in (out_obj, out_mtl, tex_png):
                if os.path.exists(fp):
                    zf.write(fp, arcname=os.path.basename(fp))

        return out_obj, f"Pintura 2K Unlit + Pacote ZIP ok ({len(data['tris'])} tris)"
    finally:
        for p in (uv_obj, uv_dump, cfg_file):
            if os.path.exists(p):
                try: os.remove(p)
                except Exception: pass


