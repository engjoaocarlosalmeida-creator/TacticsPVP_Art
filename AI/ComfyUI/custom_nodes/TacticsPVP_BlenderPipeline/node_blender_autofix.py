import os
import json
import subprocess
import tempfile
from PIL import Image

WIP_ROOT = r"J:\TacticsPVP_Art\Characters\03_WIP"
AUDIT_DIR = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix"
BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
AUTOFIX_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "autofix_V01.py")

class TacticsBlenderAutoFix:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "mesh_path": ("STRING", {"default": os.path.join(WIP_ROOT, "Lutador_F", "Lutador_F_raw.obj")}),
                "merge_distance": ("FLOAT", {"default": 0.001, "min": 0.0001, "max": 0.02, "step": 0.0005}),
                "smooth_iterations": ("INT", {"default": 3, "min": 0, "max": 20}),
                "target_height_m": ("FLOAT", {"default": 1.35, "min": 0.5, "max": 3.0, "step": 0.05}),
                "gender": (["F", "M"], {"default": "F"}),
                "character_name": ("STRING", {"default": ""}),
            },
            "optional": {
                "raw_obj_override": ("STRING", {"default": "", "forceInput": True})
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("clean_obj_path", "mesh_report")
    FUNCTION = "run_autofix"
    CATEGORY = "TacticsPVP/3D Pipeline"

    def run_autofix(self, mesh_path, merge_distance=0.001, smooth_iterations=3, target_height_m=1.35, gender="F", character_name="", raw_obj_override=""):
        c_name = (character_name or "").strip()
        if not c_name:
            raise ValueError("[ERRO DE CONFIGURACAO - TacticsBlenderAutoFix] Campo 'character_name' vazio. Acao: Preencha o nome do personagem (ex: Lutador_F) no no AutoFix para salvar em Characters\\03_WIP\\<character_name>\\.")
            
        active_mesh = (raw_obj_override or "").strip() or (mesh_path or "").strip()
        if not active_mesh or not os.path.exists(active_mesh):
            raise FileNotFoundError(f"[ERRO DE ARQUIVO - TacticsBlenderAutoFix] Malha pintada nao encontrada: {active_mesh}. Acao: Certifique-se de executar a geracao 3D e pintura 360 antes do AutoFix.")
            
        wip_dir = os.path.join(WIP_ROOT, c_name)
        os.makedirs(wip_dir, exist_ok=True)
        
        audit_dir = AUDIT_DIR
        if os.path.exists(audit_dir):
            import shutil
            shutil.rmtree(audit_dir)
        os.makedirs(audit_dir, exist_ok=True)
        
        out_obj = os.path.join(wip_dir, f"{c_name}_autofix.obj")
        out_glb = os.path.join(wip_dir, f"{c_name}_autofix.glb")
        
        report_fd, report_file = tempfile.mkstemp(suffix=".json")
        os.close(report_fd)
        
        cfg_fd, cfg_file = tempfile.mkstemp(suffix=".json")
        os.close(cfg_fd)
        
        raw_materials_json = os.path.join(wip_dir, f"{c_name}_raw_materials.json")
        material_metadata = []
        if os.path.exists(raw_materials_json):
            try:
                with open(raw_materials_json, "r", encoding="utf-8") as f_meta:
                    material_metadata = json.load(f_meta).get("materials", [])
            except Exception:
                pass
                
        cfg = {
            "character_name": c_name,
            "input_mesh": active_mesh,
            "output_obj": out_obj,
            "output_glb": out_glb,
            "report_json": report_file,
            "wip_report_json": os.path.join(wip_dir, f"{c_name}_autofix_report.json"),
            "merge_distance": float(merge_distance),
            "smooth_iterations": int(smooth_iterations),
            "target_height_m": float(target_height_m),
            "gender": str(gender),
            "audit_dir": audit_dir,
            "material_metadata": material_metadata
        }
        
        with open(cfg_file, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
            
        try:
            proc = subprocess.Popen(
                [BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", AUTOFIX_SCRIPT, "--", cfg_file],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=0x08000000,
            )
            output_lines = []
            if proc.stdout is not None:
                for line in proc.stdout:
                    line_text = line.rstrip()
                    print(line_text, flush=True)
                    output_lines.append(line_text)
            returncode = proc.wait()
            
            if returncode != 0 or not os.path.exists(out_obj):
                raise RuntimeError(f"Erro no pipeline Blender AutoFix:\n" + "\n".join(output_lines))
                
            rep = json.load(open(report_file, "r", encoding="utf-8")) if os.path.exists(report_file) else {}
            poly_cnt = rep.get("poly_count", 0)
            mat_cnt = rep.get("material_count", 0)
            report_txt = f"Poligonos: {poly_cnt} (Quads/Tris) | Materiais Nativos: {mat_cnt} | Status: Concluido"
            return (out_obj, report_txt)
        finally:
            for tmp in (cfg_file, report_file):
                if os.path.exists(tmp):
                    try:
                        os.remove(tmp)
                    except Exception:
                        pass
