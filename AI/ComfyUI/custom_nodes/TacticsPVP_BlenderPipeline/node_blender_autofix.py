import os, json, subprocess, tempfile
import numpy as np
from PIL import Image

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
AUTOFIX_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "autofix_V01.py")

class TacticsBlenderAutoFix:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "mesh_path": ("STRING", {"default": r"J:\TacticsPVP_Art\Characters\03_WIP\Lutador_F\Lutador_F_raw.obj"}),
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
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def run_autofix(self, mesh_path, merge_distance=0.001, smooth_iterations=3, target_height_m=1.35, gender="F", character_name="", raw_obj_override=""):
        c_name = (character_name or "").strip()
        if not c_name:
            raise ValueError("[ERRO DE CONFIGURACAO - TacticsBlenderAutoFix] Campo 'character_name' vazio. Acao: Preencha o nome do personagem (ex: Lutador_F) no no AutoFix para salvar em Characters\\03_WIP\\<character_name>\\.")
        active_mesh = (raw_obj_override or "").strip() or (mesh_path or "").strip()
        if not active_mesh or not os.path.exists(active_mesh):
            raise FileNotFoundError(f"[ERRO DE ARQUIVO - TacticsBlenderAutoFix] Malha bruta nao encontrada: {active_mesh}. Acao: Gere {c_name}_raw.obj no no Hunyuan3DShapeGeneration ou informe o caminho valido em 'mesh_path'.")
        wip_dir = os.path.join(r"J:\TacticsPVP_Art\Characters\03_WIP", c_name)
        os.makedirs(wip_dir, exist_ok=True)
        audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_autofix"
        if os.path.exists(audit_dir):
            import shutil
            shutil.rmtree(audit_dir)
        os.makedirs(audit_dir, exist_ok=True)
        out_obj = os.path.join(wip_dir, f"{c_name}_autofix.obj")
        report_file = tempfile.mktemp(suffix=".json")
        cfg_file = tempfile.mktemp(suffix=".json")
        cfg = {
            "input_mesh": active_mesh, "output_obj": out_obj, "report_json": report_file,
            "merge_distance": float(merge_distance), "smooth_iterations": int(smooth_iterations),
            "target_height_m": float(target_height_m), "gender": str(gender),
            "audit_dir": audit_dir,
        }
        concept_path = os.path.join(wip_dir, f"Concept_Full_{c_name}.png")
        if os.path.exists(concept_path):
            front_cut, back_cut, front_sem, back_sem, front_box, back_box, side_sem, side_box = self._build_semantic_maps(
                concept_path, audit_dir
            )
            cfg["front_sem"] = os.path.join(audit_dir, "front_sem.npy")
            cfg["back_sem"] = os.path.join(audit_dir, "back_sem.npy")
            cfg["side_sem"] = os.path.join(audit_dir, "side_sem.npy")
            cfg["front_bbox"] = front_box
            cfg["back_bbox"] = back_box
            cfg["side_bbox"] = side_box
        with open(cfg_file, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        try:
            res = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", AUTOFIX_SCRIPT, "--", cfg_file], capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=0x08000000)
            if res.returncode != 0 or not os.path.exists(out_obj):
                raise RuntimeError(f"Erro no AutoFix Blender:\n{res.stderr}\n{res.stdout}")
            rep = json.load(open(report_file, "r", encoding="utf-8")) if os.path.exists(report_file) else {}
            report_txt = f"Faces: {rep.get('faces_before')} -> {rep.get('faces_after')} | Dim: {rep.get('w',0):.2f}x{rep.get('d',0):.2f}x{rep.get('h',0):.3f}m"
            mat_counts = rep.get("material_face_counts", {})
            if mat_counts:
                report_txt += " | Materiais: " + ", ".join(f"{name}={count}" for name, count in mat_counts.items())
            return (out_obj, report_txt)
        finally:
            for tmp in (cfg_file, report_file):
                if os.path.exists(tmp):
                    try: os.remove(tmp)
                    except Exception: pass

    def _remove_background(self, image):
        rgba = np.asarray(image.convert("RGBA"))
        try:
            from rembg import remove, new_session
            result = remove(rgba, session=new_session("u2net"))
            result = np.asarray(result)
        except Exception:
            rgb = rgba[:, :, :3].astype(np.float32)
            h, w = rgb.shape[:2]
            border = np.concatenate((rgb[0, :, :], rgb[-1, :, :], rgb[:, 0, :], rgb[:, -1, :]), axis=0)
            median = np.median(border, axis=0)
            dist = np.linalg.norm(rgb - median, axis=2)
            alpha = np.where(dist > 28.0, 255, 0).astype(np.uint8)
            result = np.dstack((rgb.astype(np.uint8), alpha))
        if result.ndim == 2:
            alpha = result
        elif result.shape[2] == 4:
            alpha = result[:, :, 3]
        else:
            alpha = np.any(result[:, :, :3] < 250, axis=2).astype(np.uint8) * 255
        return np.dstack((result[:, :, :3], alpha))

    def _segment_onnx(self, rgba, model_path):
        import cv2
        import onnxruntime as ort

        rgb = rgba[:, :, :3]
        alpha = rgba[:, :, 3]
        h, w = alpha.shape
        ys, xs = np.where(alpha > 127)
        if len(xs) == 0:
            raise ValueError("Cutout has no pixels with alpha greater than 127.")
        box = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
        rgb = cv2.resize(rgb, (512, 512), interpolation=cv2.INTER_CUBIC)
        rgb = rgb.astype(np.float32) / 255.0
        mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
        std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
        rgb = (rgb - mean) / std
        x = np.transpose(rgb, (2, 0, 1))[None, ...].astype(np.float32)

        session = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])
        input_name = session.get_inputs()[0].name
        logits = session.run(None, {input_name: x})[0]
        logits_arr = np.asarray(logits, dtype=np.float32)
        upsampled_logits = np.stack([
        	cv2.resize(channel, (w, h), interpolation=cv2.INTER_LINEAR)
        	for channel in logits_arr[0]
        ], axis=0)
        atr = np.argmax(upsampled_logits, axis=0).astype(np.uint8)
        semantic = np.zeros((h, w), dtype=np.uint8)
        semantic[np.isin(atr, [11, 12, 13, 14, 15])] = 0
        semantic[np.isin(atr, [1, 2])] = 1
        semantic[np.isin(atr, [4, 7, 17])] = 2
        semantic[np.isin(atr, [5, 6, 8, 9, 10])] = 3
        semantic = cv2.medianBlur(semantic, 5)
        semantic[alpha <= 127] = 255
        return semantic.astype(np.uint8), box

    def _build_semantic_maps(self, concept_path, audit_dir):
        import cv2

        image = Image.open(concept_path).convert("RGB")
        w, h = image.size
        left_end = max(1, w // 3)
        right_start = max(0, w - w // 3)
        front_cut = self._remove_background(image.crop((0, 0, left_end, h)))
        back_cut = self._remove_background(image.crop((right_start, 0, w, h)))
        side_start = w // 3
        side_end = max(side_start + 1, (2 * w) // 3)
        side_rgba = self._remove_background(
            image.crop((side_start, 0, min(side_end, w), h))
        )

        front_img = Image.fromarray(front_cut, "RGBA")
        back_img = Image.fromarray(back_cut, "RGBA")
        side_img = Image.fromarray(side_rgba, "RGBA")
        front_img.save(os.path.join(audit_dir, "stage1_01_front_cutout.png"))
        back_img.save(os.path.join(audit_dir, "stage1_02_back_cutout.png"))
        side_img.save(os.path.join(audit_dir, "stage1_03_side_cutout.png"))

        model_path = r"J:\TacticsPVP_Art\AI\ComfyUI\models\onnx\segformer_b2_clothes.onnx"
        front_sem, front_box = self._segment_onnx(front_cut, model_path)
        back_sem, back_box = self._segment_onnx(back_cut, model_path)
        side_sem, side_box = self._segment_onnx(side_rgba, model_path)
        np.save(os.path.join(audit_dir, "front_sem.npy"), front_sem)
        np.save(os.path.join(audit_dir, "back_sem.npy"), back_sem)
        np.save(os.path.join(audit_dir, "side_sem.npy"), side_sem)

        palette = np.array([
            [222, 189, 158],
            [217, 89, 31],
            [199, 204, 184],
            [56, 64, 77],
            [0, 0, 0],
        ], dtype=np.uint8)
        front_vis = np.where(front_sem == 255, 4, front_sem)
        back_vis = np.where(back_sem == 255, 4, back_sem)
        side_vis = np.where(side_sem == 255, 4, side_sem)
        front_color = palette[front_vis]
        back_color = palette[back_vis]
        side_color = palette[side_vis]
        Image.fromarray(front_color, "RGB").save(os.path.join(audit_dir, "stage2_01_front_semantic.png"))
        Image.fromarray(back_color, "RGB").save(os.path.join(audit_dir, "stage2_02_back_semantic.png"))
        Image.fromarray(side_color, "RGB").save(os.path.join(audit_dir, "stage2_03_side_semantic.png"))
        return front_cut, back_cut, front_sem, back_sem, front_box, back_box, side_sem, side_box
