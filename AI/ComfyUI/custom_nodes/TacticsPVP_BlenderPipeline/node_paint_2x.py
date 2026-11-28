import os, trimesh, torch, numpy as np
from PIL import Image
from .paint_2x_blender import paint_from_2x_views, slice_and_upscale_views

try:
    from comfy_api.latest._util.geometry_types import MESH
except Exception:
    MESH = object

class TacticsPaint2XViews:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "clean_obj_path": ("STRING", {"forceInput": True}),
                "views_2x_dir": ("STRING", {"default": r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d"}),
            },
            "optional": {
                "concept_sheet_path": ("STRING", {"default": "", "forceInput": True}),
            }
        }
    RETURN_TYPES = ("STRING", "MESH", "STRING")
    RETURN_NAMES = ("painted_obj_path", "preview_mesh", "paint_report")
    FUNCTION = "run_paint"
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def run_paint(self, clean_obj_path, views_2x_dir, concept_sheet_path=""):
        target_source = concept_sheet_path.strip() if (concept_sheet_path and concept_sheet_path.strip()) else views_2x_dir
        out_obj, rep = paint_from_2x_views(clean_obj_path, target_source)
        tex_png = os.path.splitext(clean_obj_path).__getitem__(0) + "_albedo2k.png"
        tm = trimesh.load(out_obj, force="mesh")
        verts = torch.tensor(tm.vertices, dtype=torch.float32)
        faces = torch.tensor(tm.faces, dtype=torch.int64)
        norms = torch.tensor(tm.vertex_normals, dtype=torch.float32).unsqueeze(0) if tm.vertex_normals is not None else None
        uvs = None
        if hasattr(tm.visual, "uv") and tm.visual.uv is not None:
            uv_np = np.array(tm.visual.uv, dtype=np.float32).copy()
            uv_np[:, 1] = 1.0 - uv_np[:, 1]
            uvs = torch.tensor(uv_np, dtype=torch.float32).unsqueeze(0)
        tex = None
        if os.path.exists(tex_png):
            im = Image.open(tex_png).convert("RGB")
            tex = torch.from_numpy(np.array(im, dtype=np.float32) / 255.0).unsqueeze(0)
        mesh_obj = MESH(verts.unsqueeze(0), faces.unsqueeze(0), uvs=uvs, normals=norms, texture=tex, unlit=True) if MESH is not object else None
        return (out_obj, mesh_obj, rep)

NODE_CLASS_MAPPINGS = {"TacticsPaint2XViews": TacticsPaint2XViews}
NODE_DISPLAY_NAME_MAPPINGS = {"TacticsPaint2XViews": "6. Blender: Pintura 2x Unlit (.obj + .mtl + .zip)"}
