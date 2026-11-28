import os, numpy as np, trimesh, cv2
from PIL import Image

class TacticsFaceTextureRepair:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "glb_path": ("STRING", {"default": r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d\textured_mesh_autofix.glb"}),
                "concept_sheet_path": ("STRING", {"default": r"J:\TacticsPVP_Art\Characters\Concepts\Char_Base_Aprendiz_F.png"}),
                "head_start_ratio": ("FLOAT", {"default": 0.785, "min": 0.60, "max": 0.88, "step": 0.01}),
                "front_normal_min": ("FLOAT", {"default": 0.42, "min": 0.05, "max": 0.85, "step": 0.05}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("repaired_glb_path", "repair_report")
    FUNCTION = "repair_face"
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def repair_face(self, glb_path, concept_sheet_path, head_start_ratio, front_normal_min):
        if not os.path.exists(glb_path):
            raise FileNotFoundError(f"GLB nao encontrado: {glb_path}")
        if not os.path.exists(concept_sheet_path):
            raise FileNotFoundError(f"Folha 2D nao encontrada: {concept_sheet_path}")

        sheet = Image.open(concept_sheet_path).convert("RGB")
        sw, sh = sheet.size
        front_view = sheet.crop((0, 0, sw // 3 if sw >= int(sh * 1.4) else sw, sh))
        f_arr = np.array(front_view, dtype=np.uint8)
        bg = np.median(np.vstack([f_arr[0, :], f_arr[-1, :], f_arr[:, 0], f_arr[:, -1]]), axis=0)
        fg = np.linalg.norm(f_arr.astype(np.float32) - bg, axis=2) > 26.0
        ys, xs = np.where(fg)
        if len(ys) == 0:
            raise RuntimeError("Silhueta frontal nao detectada na folha 2D.")
        fy0, fy1, fx0, fx1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())
        fh_2d = max(fy1 - fy0, 1)
        fcx_2d = 0.5 * (fx0 + fx1)

        mesh = trimesh.load(glb_path, force="mesh")
        if not hasattr(mesh.visual, "uv") or mesh.visual.uv is None:
            raise RuntimeError("Malha sem coordenadas UV.")
        tex_img = getattr(mesh.visual.material, "baseColorTexture", None) or getattr(mesh.visual.material, "image", None)
        if tex_img is None:
            raise FileNotFoundError("Textura embutida nao encontrada no GLB.")

        tex = np.array(tex_img.convert("RGB"), dtype=np.uint8)
        th, tw = tex.shape[:2]

        verts = mesh.vertices
        norms = mesh.vertex_normals
        uvs = mesh.visual.uv
        faces = mesh.faces

        vmin, vmax = verts.min(axis=0), verts.max(axis=0)
        h_3d = max(float(vmax[1] - vmin[1]), 1e-4)
        y_cut = float(vmin[1]) + float(head_start_ratio) * h_3d
        y_top = float(vmin[1]) + 0.90 * h_3d
        cx_3d = 0.5 * float(vmin[0] + vmax[0])

        f_verts = verts[faces]
        f_norms = norms[faces]
        f_uvs = uvs[faces]

        face_y = f_verts[:, :, 1].mean(axis=1)
        face_x = np.abs(f_verts[:, :, 0].mean(axis=1) - cx_3d)
        face_nz = f_norms[:, :, 2].mean(axis=1)
        target_faces = np.where(
            (face_y >= y_cut) &
            (face_y <= y_top) &
            (face_x <= 0.115 * h_3d) &
            (face_nz >= float(front_normal_min))
        )[0]

        reprojected = 0
        for fi in target_faces:
            tri_v = f_verts[fi]
            tri_uv = f_uvs[fi]
            rel_y = (float(vmax[1]) - tri_v[:, 1]) / h_3d
            py_2d = np.clip(fy0 + rel_y * fh_2d, 0, sh - 1)
            rel_x = (tri_v[:, 0] - cx_3d) / h_3d
            px_2d = np.clip(fcx_2d + rel_x * fh_2d, 0, front_view.width - 1)

            u_px = np.clip(tri_uv[:, 0] * (tw - 1), 0, tw - 1)
            v_px = np.clip((1.0 - tri_uv[:, 1]) * (th - 1), 0, th - 1)

            src_pts = np.stack([px_2d, py_2d], axis=1).astype(np.float32)
            dst_pts = np.stack([u_px, v_px], axis=1).astype(np.float32)
            x_min, y_min = max(0, int(np.floor(dst_pts[:, 0].min())) - 1), max(0, int(np.floor(dst_pts[:, 1].min())) - 1)
            x_max, y_max = min(tw - 1, int(np.ceil(dst_pts[:, 0].max())) + 1), min(th - 1, int(np.ceil(dst_pts[:, 1].max())) + 1)
            if x_max <= x_min or y_max <= y_min:
                continue

            M = cv2.getAffineTransform(src_pts, dst_pts - np.array([x_min, y_min], dtype=np.float32))
            patch = cv2.warpAffine(f_arr, M, (x_max - x_min + 1, y_max - y_min + 1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            mask = np.zeros((y_max - y_min + 1, x_max - x_min + 1), dtype=np.uint8)
            cv2.fillConvexPoly(mask, np.round(dst_pts - np.array([x_min, y_min])).astype(np.int32), 255)
            roi = tex[y_min:y_max + 1, x_min:x_max + 1]
            valid_p = (mask > 0) & (np.linalg.norm(patch.astype(np.float32) - bg, axis=2) > 38.0)
            roi[valid_p] = patch[valid_p]
            tex[y_min:y_max + 1, x_min:x_max + 1] = roi
            reprojected += 1

        new_tex = Image.fromarray(tex, "RGB")
        if hasattr(mesh.visual.material, "baseColorTexture"):
            mesh.visual.material.baseColorTexture = new_tex
        else:
            mesh.visual.material.image = new_tex

        if hasattr(mesh.visual.material, 'metallicFactor'): mesh.visual.material.metallicFactor = 0.0
        if hasattr(mesh.visual.material, 'roughnessFactor'): mesh.visual.material.roughnessFactor = 1.0
        out_glb = os.path.splitext(glb_path).__getitem__(0) + "_facerepair.glb"
        mesh.export(out_glb)
        return (out_glb, f"Triangulos faciais reprojetados: {reprojected}")





