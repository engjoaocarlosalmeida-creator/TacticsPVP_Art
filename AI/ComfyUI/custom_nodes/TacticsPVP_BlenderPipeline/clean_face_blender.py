import os, json, subprocess, tempfile, numpy as np, cv2
from PIL import Image

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
REPAIR_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "repair_face_V01.py")

def repair_face_clean(glb_path, concept_sheet_path):
    tex_tmp = tempfile.mktemp(suffix=".png")
    out_glb = os.path.splitext(glb_path)[0] + "_faceok.glb"
    uv_dump = tempfile.mktemp(suffix=".json")
    cfg_file = tempfile.mktemp(suffix=".json")
    try:
        json.dump({"mode": "dump", "input_glb": glb_path, "tex_png": tex_tmp, "dump_json": uv_dump}, open(cfg_file, "w", encoding="utf-8"))
        res1 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "-P", REPAIR_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
        if res1.returncode != 0 or not os.path.exists(uv_dump):
            raise RuntimeError(f"Falha no dump facial Blender:\n{res1.stderr}\n{res1.stdout}")

        data = json.load(open(uv_dump, "r", encoding="utf-8"))
        sheet = Image.open(concept_sheet_path).convert("RGB")
        sw, sh = sheet.size
        fv = sheet.crop((0, 0, sw // 3 if sw >= int(sh * 1.4) else sw, sh))
        f_arr = np.array(fv, dtype=np.uint8)
        bg = np.median(np.vstack([f_arr[0, :], f_arr[-1, :], f_arr[:, 0], f_arr[:, -1]]), axis=0)
        ys, xs = np.where(np.linalg.norm(f_arr.astype(np.float32) - bg, axis=2) > 26.0)
        fy0, fy1 = int(ys.min()), int(ys.max())
        fh_2d = max(fy1 - fy0, 1)
        fcx_2d = float(np.median(xs[(ys >= fy0 + int(0.08 * fh_2d)) & (ys <= fy0 + int(0.22 * fh_2d))]))

        tex = np.array(Image.open(tex_tmp).convert("RGB"), dtype=np.uint8)
        th, tw = tex.shape[:2]
        h_3d = max(data["max_z"] - data["min_z"], 1e-4)
        cnt = 0
        for vs, us in data["tris"]:
            src = np.array([[fcx_2d + (vx / h_3d) * fh_2d, fy0 + ((data["max_z"] - vz) / h_3d) * fh_2d] for vx, vz in vs], dtype=np.float32)
            dst = np.array([[u * (tw - 1), (1.0 - v) * (th - 1)] for u, v in us], dtype=np.float32)
            x0, y0 = max(0, int(dst[:, 0].min()) - 1), max(0, int(dst[:, 1].min()) - 1)
            x1, y1 = min(tw - 1, int(dst[:, 0].max()) + 1), min(th - 1, int(dst[:, 1].max()) + 1)
            if x1 <= x0 or y1 <= y0: continue
            M = cv2.getAffineTransform(src, dst - np.array([x0, y0], dtype=np.float32))
            patch = cv2.warpAffine(f_arr, M, (x1 - x0 + 1, y1 - y0 + 1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            mask = np.zeros((y1 - y0 + 1, x1 - x0 + 1), dtype=np.uint8)
            cv2.fillConvexPoly(mask, np.round(dst - np.array([x0, y0])).astype(np.int32), 255)
            roi = tex[y0:y1 + 1, x0:x1 + 1]
            vp = (mask > 0) & (np.linalg.norm(patch.astype(np.float32) - bg, axis=2) > 38.0)
            roi[vp] = patch[vp]
            tex[y0:y1 + 1, x0:x1 + 1] = roi
            cnt += 1

        Image.fromarray(tex).save(tex_tmp)
        json.dump({"mode": "pack", "input_glb": glb_path, "tex_png": tex_tmp, "output_glb": out_glb}, open(cfg_file, "w", encoding="utf-8"))
        res2 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "-P", REPAIR_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
        if res2.returncode != 0 or not os.path.exists(out_glb):
            raise RuntimeError(f"Falha no pack facial Blender:\n{res2.stderr}\n{res2.stdout}")
        return out_glb, f"Rosto limpo reprojetado ({cnt} faces)"
    finally:
        for tmp in (tex_tmp, uv_dump, cfg_file):
            if os.path.exists(tmp):
                try: os.remove(tmp)
                except Exception: pass
