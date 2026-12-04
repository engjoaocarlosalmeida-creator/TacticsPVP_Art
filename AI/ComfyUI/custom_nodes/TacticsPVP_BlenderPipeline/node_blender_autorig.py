import os, json, glob, subprocess, tempfile

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
AUTORIG_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "autorig_V01.py")

def _scan_painted_objs():
    patterns = [
        r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d\*.obj",
        r"J:\TacticsPVP_Art\Characters\03_WIP\**\*.obj"
    ]
    files = []
    for p in patterns:
        files.extend(glob.glob(p, recursive=True))
    try:
        files.sort(key=lambda x: (0 if "_painted2x.obj" in x else 1, -os.path.getmtime(x)))
    except Exception:
        pass
    fallback = r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d\untextured_mesh_autofix_painted2x.obj"
    if not files:
        files = [fallback]
    return files

class TacticsBlenderAutoRig:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "mesh_path": (_scan_painted_objs(),),
                "target_height_m": ("FLOAT", {"default": 1.35, "min": 0.5, "max": 3.0, "step": 0.05}),
                "gender": (["F", "M"], {"default": "F"}),
                "character_name": ("STRING", {"default": "Sparring_F"}),
            }
        }
    @classmethod
    def IS_CHANGED(cls, **kwargs):
        return float("nan")

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("rigged_glb_path", "rig_report")
    FUNCTION = "run_autorig"
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def run_autorig(self, mesh_path, target_height_m=1.35, gender="F", character_name="Sparring_F"):
        if not os.path.exists(mesh_path):
            raise FileNotFoundError(f"Malha nao encontrada: {mesh_path}")
        
        # Padronizacao de Pastas 03_WIP e 04_Ready_Godot
        wip_dir = os.path.join(r"J:\TacticsPVP_Art\Characters\03_WIP", character_name)
        ready_dir = r"J:\TacticsPVP_Art\Characters\04_Ready_Godot"
        os.makedirs(wip_dir, exist_ok=True)
        os.makedirs(ready_dir, exist_ok=True)

        out_glb = os.path.join(ready_dir, f"{character_name}_V01.glb")
        report_file = tempfile.mktemp(suffix=".json")
        cfg_file = tempfile.mktemp(suffix=".json")
        cfg = {"input_mesh": mesh_path, "output_glb": out_glb, "report_json": report_file, "target_height_m": float(target_height_m), "gender": str(gender)}
        with open(cfg_file, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        try:
            res = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", AUTORIG_SCRIPT, "--", cfg_file], capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=0x08000000)
            if res.returncode != 0 or not os.path.exists(out_glb):
                raise RuntimeError(f"Erro no AutoRig Blender:\n{res.stderr}\n{res.stdout}")
            rep = json.load(open(report_file, "r", encoding="utf-8")) if os.path.exists(report_file) else {}
            rep_txt = f"Ossos: {rep.get('bone_count')} | Skinning: {rep.get('skin_status')} | Altura: {rep.get('height_m',0):.3f}m"
            return (out_glb, rep_txt)
        finally:
            for tmp in (cfg_file, report_file):
                if os.path.exists(tmp):
                    try: os.remove(tmp)
                    except Exception: pass
