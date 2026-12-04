import os, re, gc, shutil, ctypes, numpy as np, trimesh, torch, comfy.model_management as mm
from PIL import Image
try:
    from comfy_api.latest._util.geometry_types import MESH
except Exception:
    MESH = object
from .node_blender_autofix import TacticsBlenderAutoFix
from .node_part_segmenter import TacticsMeshPartSegmenter
from .paint_2x_blender import paint_from_2x_views
from .node_blender_autorig import TacticsBlenderAutoRig

def _free_vram_and_ram(tag=""):
    print(f"[TacticsPipeline] Liberando VRAM + RAM ({tag})...")
    mm.unload_all_models(); mm.soft_empty_cache(); gc.collect()
    if torch.cuda.is_available(): torch.cuda.empty_cache(); torch.cuda.ipc_collect()
    try: ctypes.windll.psapi.EmptyWorkingSet(ctypes.windll.kernel32.GetCurrentProcess())
    except Exception: pass

def _infer_meta(concept_path, name_in, gender_in):
    stem = os.path.splitext(os.path.basename(concept_path)).__getitem__(0)
    auto_name = re.sub(r"^(Concept_Full_|Char_|Mago_|Guerreiro_|Lutador_|Tank_|Base_)+", "", stem, flags=re.IGNORECASE)
    if not auto_name:
        auto_name = re.sub(r"^(Concept_Full_|Char_)+", "", stem, flags=re.IGNORECASE)
    name = auto_name if (not name_in.strip() or name_in.strip().upper() == "AUTO") else name_in.strip()
    g = gender_in.upper()
    if g == "AUTO":
        g = "M" if stem.upper().endswith("_M") else "F"
    return name, g

def _glb_to_comfy_mesh(glb_path, tex_png_path=None):
    tm = trimesh.load(glb_path, force="mesh")
    verts = torch.tensor(tm.vertices, dtype=torch.float32)
    faces = torch.tensor(tm.faces, dtype=torch.int64)
    norms = torch.tensor(tm.vertex_normals, dtype=torch.float32).unsqueeze(0) if tm.vertex_normals is not None else None
    uvs = None
    if hasattr(tm.visual, "uv") and tm.visual.uv is not None:
        uv_np = np.array(tm.visual.uv, dtype=np.float32).copy()
        uv_np[:, 1] = 1.0 - uv_np[:, 1]
        uvs = torch.tensor(uv_np, dtype=torch.float32).unsqueeze(0)
    tex = None
    if tex_png_path and os.path.exists(tex_png_path):
        im = Image.open(tex_png_path).convert("RGB")
        tex = torch.from_numpy(np.array(im, dtype=np.float32) / 255.0).unsqueeze(0)
    return MESH(verts.unsqueeze(0), faces.unsqueeze(0), uvs=uvs, normals=norms, texture=tex, unlit=True) if MESH is not object else None

class TacticsPostProcessGLB:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "mesh_untextured": ("HY3D_MESH",),
                "concept_sheet_path": ("STRING", {"default": r"J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\Concept_Full_Lutador_F.png"}),
                "character_name": ("STRING", {"default": "AUTO"}),
                "gender": (["AUTO", "F", "M"], {"default": "AUTO"}),
                "target_height_m": ("FLOAT", {"default": 1.35, "min": 0.5, "max": 3.0, "step": 0.05}),
            }
        }
    RETURN_TYPES = ("MESH", "STRING", "STRING")
    RETURN_NAMES = ("refined_mesh", "final_rigged_glb", "pipeline_report")
    FUNCTION = "run_full_pipeline"
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def run_full_pipeline(self, mesh_untextured, concept_sheet_path, character_name, gender, target_height_m):
        out_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d"
        os.makedirs(out_dir, exist_ok=True)
        char_name, real_gender = _infer_meta(concept_sheet_path, character_name, gender)
        raw_glb = os.path.join(out_dir, f"{char_name}_raw.glb")
        if isinstance(mesh_untextured, str) and os.path.exists(mesh_untextured):
            shutil.copy2(mesh_untextured, raw_glb)
        elif hasattr(mesh_untextured, "export"):
            mesh_untextured.export(raw_glb)
        else:
            raise FileNotFoundError(f"Malha bruta nao encontrada: {mesh_untextured}")

        _free_vram_and_ram("Antes do Blender")
        g1, r1 = TacticsBlenderAutoFix().run_autofix(raw_glb, 0.001, 64, 3, True, target_height_m, real_gender)
        g2, r2 = TacticsMeshPartSegmenter().segment_parts(g1)
        g3, r3 = paint_from_2x_views(g2, out_dir)
        tex_png = os.path.splitext(g2).__getitem__(0) + "_albedo2x.png"
        g4, r4 = TacticsBlenderAutoRig().run_autorig(g3, target_height_m, real_gender, char_name)

        final_dir = r"J:\TacticsPVP_Art\Characters\04_Ready_Godot"
        os.makedirs(final_dir, exist_ok=True)
        final_glb = os.path.join(final_dir, f"{char_name}_V01.glb")
        
        # O g4 já deve ser o arquivo final gerado pelo TacticsBlenderAutoRig
        if os.path.exists(g4) and g4 != final_glb:
            if os.path.exists(final_glb): os.remove(final_glb)
            os.replace(g4, final_glb)

        preview_mesh = _glb_to_comfy_mesh(final_glb, tex_png)
        _free_vram_and_ram("Pos-Pipeline")
        return (preview_mesh, final_glb, f"FINAL ({char_name} | {real_gender}): {final_glb}\n {r1}\n {r2}\n {r3}\n {r4}")

