import os, json, subprocess, tempfile

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
SEG_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "segment_parts_V01.py")

class TacticsMeshPartSegmenter:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "glb_path": ("STRING", {"default": r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d\textured_mesh_autofix_facerepair.glb"}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("segmented_glb_path", "segment_report")
    FUNCTION = "segment_parts"
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def segment_parts(self, glb_path):
        if not os.path.exists(glb_path):
            raise FileNotFoundError(f"GLB nao encontrado: {glb_path}")
        out_glb = os.path.splitext(glb_path).__getitem__(0) + "_parts.glb"
        rep_file = tempfile.mktemp(suffix=".json")
        cfg_file = tempfile.mktemp(suffix=".json")
        with open(cfg_file, "w", encoding="utf-8") as f:
            json.dump({"input_glb": glb_path, "output_glb": out_glb, "report_json": rep_file}, f)
        try:
            res = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", SEG_SCRIPT, "--", cfg_file], capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=0x08000000)
            if res.returncode != 0:
                raise RuntimeError(f"Erro no Segmenter:\n{res.stderr}\n{res.stdout}")
            rep = {}
            if os.path.exists(rep_file):
                with open(rep_file, "r", encoding="utf-8") as rf:
                    rep = json.load(rf)
            return (out_glb, f"Partes criadas: {rep.get('parts', [])}")
        finally:
            for t in (cfg_file, rep_file):
                if os.path.exists(t):
                    try: os.remove(t)
                    except Exception: pass




