import os, json, subprocess, tempfile

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
AUTOFIX_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "autofix.py")

class TacticsBlenderAutoFix:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "mesh_path": ("STRING", {"default": r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d\untextured_mesh.obj"}),
                "merge_distance": ("FLOAT", {"default": 0.001, "min": 0.0001, "max": 0.02, "step": 0.0005}),
                "smooth_iterations": ("INT", {"default": 3, "min": 0, "max": 20}),
                "target_height_m": ("FLOAT", {"default": 1.35, "min": 0.5, "max": 3.0, "step": 0.05}),
                "gender": (["F", "M"], {"default": "F"}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("clean_obj_path", "mesh_report")
    FUNCTION = "run_autofix"
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def run_autofix(self, mesh_path, merge_distance=0.001, smooth_iterations=3, target_height_m=1.35, gender="F"):
        if not os.path.exists(mesh_path):
            raise FileNotFoundError(f"Malha nao encontrada: {mesh_path}")
        out_obj = os.path.splitext(mesh_path).__getitem__(0) + "_autofix.obj"
        report_file = tempfile.mktemp(suffix=".json")
        cfg_file = tempfile.mktemp(suffix=".json")
        cfg = {
            "input_mesh": mesh_path, "output_obj": out_obj, "report_json": report_file,
            "merge_distance": float(merge_distance), "smooth_iterations": int(smooth_iterations),
            "target_height_m": float(target_height_m), "gender": str(gender),
        }
        with open(cfg_file, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        try:
            res = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", AUTOFIX_SCRIPT, "--", cfg_file], capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=0x08000000)
            if res.returncode != 0 or not os.path.exists(out_obj):
                raise RuntimeError(f"Erro no AutoFix Blender:\n{res.stderr}\n{res.stdout}")
            rep = json.load(open(report_file, "r", encoding="utf-8")) if os.path.exists(report_file) else {}
            report_txt = f"Faces: {rep.get('faces_before')} -> {rep.get('faces_after')} | Dim: {rep.get('w',0):.2f}x{rep.get('d',0):.2f}x{rep.get('h',0):.3f}m"
            return (out_obj, report_txt)
        finally:
            for tmp in (cfg_file, report_file):
                if os.path.exists(tmp):
                    try: os.remove(tmp)
                    except Exception: pass
