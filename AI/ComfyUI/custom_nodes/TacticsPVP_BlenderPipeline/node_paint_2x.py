import os, glob, trimesh, torch, numpy as np
from PIL import Image
from .paint_2x_blender import paint_from_2x_views, paint_from_mv_batch

try:
    from comfy_api.latest._util.geometry_types import MESH
except Exception:
    MESH = object

def _scan_clean_objs():
    pattern = r"J:\TacticsPVP_Art\Characters\03_WIP\**\*_autofix.obj"
    files = glob.glob(pattern, recursive=True)
    clean_files = [f for f in files if not f.endswith("_painted2x.obj")]
    try:
        clean_files.sort(key=os.path.getmtime, reverse=True)
    except Exception:
        pass
    fallback = r"J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\Lutador_F_autofix.obj"
    if not clean_files:
        clean_files = [fallback]
    return clean_files

class TacticsPaint2XViews:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "clean_obj_path": (_scan_clean_objs(),),
                "views_2x_dir": ("STRING", {"default": r"J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F"}),
            },
            "optional": {
                "concept_sheet_path": ("STRING", {"default": "", "forceInput": True}),
                "clean_obj_override": ("STRING", {"default": "", "forceInput": True}),
                "mv_images": ("IMAGE",),
            }
        }
    @classmethod
    def IS_CHANGED(cls, **kwargs):
        return float("nan")
    RETURN_TYPES = ("STRING", "MESH", "STRING")
    RETURN_NAMES = ("painted_obj_path", "preview_mesh", "paint_report")
    FUNCTION = "run_paint"
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def run_paint(self, clean_obj_path, views_2x_dir, concept_sheet_path="", clean_obj_override="", mv_images=None):
        mesh_in = (clean_obj_override.strip() if (clean_obj_override and clean_obj_override.strip()) else clean_obj_path) or ""
        mesh_in = mesh_in.strip()
        if not mesh_in or not os.path.exists(mesh_in):
            raise FileNotFoundError(f"[ERRO DE ARQUIVO - TacticsPaint2XViews] Malha limpa (_autofix.obj) nao encontrada: {mesh_in}. Acao: Execute a Etapa 02 (02_Workflow_3D_Malha_Base) para gerar o arquivo _autofix.obj antes da pintura.")

        mesh_dir = os.path.dirname(mesh_in)
        mesh_base = os.path.splitext(os.path.basename(mesh_in))[0]
        for suffix in ("_autofix", "_clean", "_base"):
            if mesh_base.lower().endswith(suffix):
                mesh_base = mesh_base[:-len(suffix)]
                break
        character_name = mesh_base
        
        if mv_images is not None:
            out_obj, rep = paint_from_mv_batch(mesh_in, mv_images)
        else:
            target_input = concept_sheet_path.strip() if (concept_sheet_path and concept_sheet_path.strip()) else ""
            if not target_input:
                auto_sheet = os.path.join(mesh_dir, f"Concept_Full_{character_name}.png")
                target_input = auto_sheet if os.path.exists(auto_sheet) else (views_2x_dir or "").strip()
            if not target_input or not os.path.exists(target_input):
                raise FileNotFoundError(f"[ERRO DE ARQUIVO - TacticsPaint2XViews] Imagem Concept_Full ou pasta de vistas 2X nao encontrada: {target_input}. Acao: Verifique o caminho da imagem no no LoadHunyuan3DImage.")
            out_obj, rep = paint_from_2x_views(mesh_in, target_input)
        tex_png = os.path.splitext(mesh_in).__getitem__(0) + "_albedo2k.png"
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
