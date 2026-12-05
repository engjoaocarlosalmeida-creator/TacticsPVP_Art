import os, json, subprocess, tempfile, re
from typing import Any, cast
import numpy as np
from PIL import Image

ART_ROOT = r"J:\TacticsPVP_Art"
MODELS_DIR = os.path.join(ART_ROOT, "AI", "ComfyUI", "models")
WIP_ROOT = os.path.join(ART_ROOT, "Characters", "03_WIP")
AUDIT_DIR = os.path.join(ART_ROOT, "AI", "ComfyUI", "output", "_audit_autofix")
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
    CATEGORY = "Tactics-PvP/3D Pipeline"

    def run_autofix(self, mesh_path, merge_distance=0.001, smooth_iterations=3, target_height_m=1.35, gender="F", character_name="", raw_obj_override=""):
        c_name = (character_name or "").strip()
        if not c_name:
            raise ValueError("[ERRO DE CONFIGURACAO - TacticsBlenderAutoFix] Campo 'character_name' vazio. Acao: Preencha o nome do personagem (ex: Lutador_F) no no AutoFix para salvar em Characters\\03_WIP\\<character_name>\\.")
        active_mesh = (raw_obj_override or "").strip() or (mesh_path or "").strip()
        if not active_mesh or not os.path.exists(active_mesh):
            raise FileNotFoundError(f"[ERRO DE ARQUIVO - TacticsBlenderAutoFix] Malha bruta nao encontrada: {active_mesh}. Acao: Gere {c_name}_raw.obj no no Hunyuan3DShapeGeneration ou informe o caminho valido em 'mesh_path'.")
        wip_dir = os.path.join(WIP_ROOT, c_name)
        os.makedirs(wip_dir, exist_ok=True)
        audit_dir = AUDIT_DIR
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
            image = Image.open(concept_path).convert("RGB")
            width, height = image.size
            front_cut = self._remove_background(image.crop((0, 0, max(1, width // 3), height)))
            back_cut = self._remove_background(image.crop((max(0, width - width // 3), 0, width, height)))
            Image.fromarray(front_cut, "RGBA").save(os.path.join(audit_dir, "stage1_01_front_cutout.png"))
            Image.fromarray(back_cut, "RGBA").save(os.path.join(audit_dir, "stage1_02_back_cutout.png"))
            prompt_nouns = self._extract_visual_nouns(active_mesh)
            front_seg, back_seg, seg_labels, seg_colors = self._build_micro_masks(
                front_cut, back_cut, prompt_nouns, audit_dir
            )
            np.save(os.path.join(audit_dir, "front_seg.npy"), front_seg)
            np.save(os.path.join(audit_dir, "back_seg.npy"), back_seg)
            np.save(os.path.join(audit_dir, "front_alpha.npy"), front_cut[:, :, 3])
            np.save(os.path.join(audit_dir, "back_alpha.npy"), back_cut[:, :, 3])
            cfg["front_seg"] = os.path.join(audit_dir, "front_seg.npy")
            cfg["back_seg"] = os.path.join(audit_dir, "back_seg.npy")
            cfg["front_alpha"] = os.path.join(audit_dir, "front_alpha.npy")
            cfg["back_alpha"] = os.path.join(audit_dir, "back_alpha.npy")
            cfg["seg_labels"] = seg_labels
            cfg["seg_colors"] = seg_colors
        with open(cfg_file, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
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
                raise RuntimeError(f"Erro no AutoFix Blender:\n" + "\n".join(output_lines))
            rep = json.load(open(report_file, "r", encoding="utf-8")) if os.path.exists(report_file) else {}
            report_txt = f"Faces: {rep.get('faces_before')} -> {rep.get('faces_after')} | Dim: {rep.get('w',0):.2f}x{rep.get('d',0):.2f}x{rep.get('h',0):.3f}m"
            mat_counts = rep.get("material_face_counts", {})
            if mat_counts:
                report_txt += " | Materiais: " + ", ".join(f"{name}={count}" for name, count in mat_counts.items())
            return (out_obj, report_txt)
        finally:
            for tmp in (cfg_file, report_file):
                if os.path.exists(tmp):
                    os.remove(tmp)

    def _extract_visual_nouns(self, mesh_path):
        character_dir = os.path.dirname(os.path.abspath(mesh_path))
        text_parts = []
        found_source = False
        for filename in ("prompt_3d.txt", "manifest.json"):
            path = os.path.join(character_dir, filename)
            if not os.path.exists(path):
                continue
            found_source = True
            if filename.endswith(".json"):
                with open(path, "r", encoding="utf-8") as source_file:
                    data = json.load(source_file)
                text_parts.append(json.dumps(data, ensure_ascii=False))
            else:
                with open(path, "r", encoding="utf-8") as source_file:
                    text_parts.append(source_file.read())
        if not found_source:
            raise FileNotFoundError(
                f"Stage 01 exports are missing from {character_dir}. Export the Stage 01 package "
                "with aprovar_exportacao=True in node '18. Exportar Pacote 2D->3D' so Stage 02 "
                "uses the same character description."
            )
        text = " ".join(text_parts).lower()
        text = re.split(r"eroticism and sensuality|clean quad topology", text, maxsplit=1)[0]
        leading_descriptors = {
            "a", "an", "the", "vibrant", "neat", "short", "long", "thick", "wavy",
            "warm", "fair", "thin-line", "sly", "rustic", "coarse-woven", "deep",
            "plunging", "open", "mid-forearm", "folded", "skintight", "matte",
            "pitch-black", "heavy", "symmetrical", "clean", "empty", "wide", "dark",
            "brown", "medieval", "centered", "chunky", "fingerless", "knee-high",
            "soft", "high-heeled", "buckled",
        }
        excluded_tokens = {
            "character", "model", "brawler", "skin", "eyes", "half-smirk", "smirk",
            "neck", "collarbone", "head", "spine", "profile", "hips", "contour",
            "neckline", "gap", "seams", "sides", "ears", "forehead", "background", "bust",
            "anime", "game", "sheet", "render", "orthographic", "view", "views",
            "style", "fantasy", "studio", "quality",
        }
        nouns = []
        for phrase in re.split(
            r",|\b(?:with|and|without|leaving|revealing|tucked|hanging|arching|separated|covering)\b",
            text,
        ):
            words = re.findall(r"[a-z][a-z-]*", phrase)
            while words and words[0] in leading_descriptors:
                words.pop(0)
            words = [word for word in words if word not in excluded_tokens]
            candidate = " ".join(words).strip()
            if candidate and candidate not in nouns:
                nouns.append(candidate)
        print(f"[2.5B] Extracted visual nouns from Stage 01: {nouns}", flush=True)
        return nouns

    def _build_micro_masks(self, front_cut, back_cut, nouns, audit_dir):
        import gc
        import colorsys
        import cv2
        import torch

        gdino_dir = os.path.join(MODELS_DIR, "grounding_dino", "grounding-dino-tiny")
        sam_ckpt = os.path.join(MODELS_DIR, "sam2", "sam2.1_hiera_small.pt")
        h, w = front_cut.shape[:2]
        front_seg = np.zeros((h, w), dtype=np.uint16)
        front_alpha = front_cut[:, :, 3]
        front_seg[front_alpha > 128] = 1
        bh, bw = back_cut.shape[:2]
        back_seg = np.zeros((bh, bw), dtype=np.uint16)
        back_alpha = back_cut[:, :, 3]
        back_seg[back_alpha > 128] = 1
        seg_labels = {1: "01_MAT_Skin"}
        next_id = 2

        missing = []
        if not os.path.isdir(gdino_dir):
            missing.append(f"GroundingDINO model directory not found: {gdino_dir}")
        if not os.path.exists(sam_ckpt):
            missing.append(f"SAM 2.1 checkpoint not found: {sam_ckpt}")
        if not nouns:
            missing.append("Stage 01 visual nouns are empty")
        if missing:
            print(f"[2.5B] Micro-mask warning: {'; '.join(missing)}", flush=True)

        model: Any = None
        predictor: Any = None
        try:
            from transformers import AutoProcessor, AutoModelForZeroShotObjectDetection

            if missing:
                raise FileNotFoundError("; ".join(missing))

            device = "cuda" if torch.cuda.is_available() else "cpu"
            processor = AutoProcessor.from_pretrained(gdino_dir, local_files_only=True)
            model = AutoModelForZeroShotObjectDetection.from_pretrained(
                gdino_dir,
                local_files_only=True,
            ).to(device).eval()
            from sam2.build_sam import build_sam2
            from sam2.sam2_image_predictor import SAM2ImagePredictor

            sam = build_sam2("configs/sam2.1/sam2.1_hiera_s.yaml", sam_ckpt, device=device)
            predictor = SAM2ImagePredictor(sam)

            if predictor is not None:
                text = ". ".join(nouns) + "."

                def grounded_view(rgba, seg_mask):
                    nonlocal next_id
                    rgb = rgba[:, :, :3]
                    pil_image = Image.fromarray(rgb, "RGB")
                    inputs = processor(images=pil_image, text=text, return_tensors="pt").to(device)
                    with torch.inference_mode():
                        outputs = model(**inputs)
                    results = processor.post_process_grounded_object_detection(
                        outputs,
                        inputs.input_ids,
                        threshold=0.26,
                        text_threshold=0.24,
                        target_sizes=[pil_image.size[::-1]],
                    )
                    detections = results[0]
                    boxes = detections.get("boxes", [])
                    labels = detections.get("text_labels", detections.get("labels", []))
                    if hasattr(boxes, "tolist"):
                        boxes = boxes.tolist()
                    active_predictor = predictor
                    if active_predictor is None:
                        return seg_mask
                    active_predictor.set_image(np.asarray(pil_image.convert("RGB")))
                    total_area = float(seg_mask.shape[0] * seg_mask.shape[1])
                    detected_masks = []
                    for box, label in zip(boxes, labels):
                        x1, y1, x2, y2 = [float(v) for v in box]
                        box_area = max(0.0, (x2 - x1) * (y2 - y1))
                        if box_area > total_area * 0.55:
                            continue
                        normalized = str(label).strip().lower()
                        if not normalized:
                            continue
                        box_array = np.array([[x1, y1, x2, y2]], dtype=np.float32)
                        masks, _, _ = active_predictor.predict(
                            box=box_array,
                            multimask_output=False,
                        )
                        mask = np.asarray(masks[0] if getattr(masks, "ndim", 0) == 3 else masks, dtype=bool)
                        if mask.shape != seg_mask.shape:
                            mask = cv2.resize(mask.astype(np.uint8), (seg_mask.shape[1], seg_mask.shape[0]), interpolation=cv2.INTER_NEAREST).astype(bool)
                        mask &= rgba[:, :, 3] > 128
                        if not np.any(mask):
                            continue
                        noun_token = re.sub(r"[^a-z0-9]+", "_", normalized).strip("_").title()
                        slot_label = f"02_MAT_{noun_token}"
                        detected_masks.append((int(np.count_nonzero(mask)), mask, slot_label))
                    for _, mask, slot_label in sorted(detected_masks, key=lambda item: item[0], reverse=True):
                        existing_id = next((key for key, value in seg_labels.items() if value == slot_label), 0)
                        if existing_id == 0:
                            existing_id = next_id
                            seg_labels[existing_id] = slot_label
                            next_id += 1
                        seg_mask[mask] = existing_id
                    return seg_mask

                front_seg = grounded_view(front_cut, front_seg)
                back_seg = grounded_view(back_cut, back_seg)
        except Exception as err:
            print(f"[2.5B] GroundingDINO/SAM 2.1 warning; retaining silhouette skin labels: {err}", flush=True)
        finally:
            del model, predictor
            gc.collect()
            if torch.cuda.is_available():
                torch.cuda.empty_cache()

        active_ids = sorted(set(np.unique(front_seg).tolist()) | set(np.unique(back_seg).tolist()))
        seg_colors = {"01_MAT_Skin": [0.88, 0.68, 0.56, 1.0]}
        piece_ids = [seg_id for seg_id in active_ids if seg_id != 1]
        for color_index, seg_id in enumerate(piece_ids):
            hue = color_index / max(len(piece_ids), 1)
            rgb = colorsys.hsv_to_rgb(hue, 0.78, 0.88)
            if int(seg_id) == 0:
                continue
            seg_colors[seg_labels[int(seg_id)]] = [float(channel) for channel in rgb] + [1.0]
        print(f"[2.5B] Unified segmentation labels: {seg_labels}", flush=True)

        def colorize_segmentation(seg_mask):
            visual = np.zeros((*seg_mask.shape, 3), dtype=np.uint8)
            for seg_id in active_ids:
                if int(seg_id) == 0:
                    continue
                slot_label = seg_labels[int(seg_id)]
                color = np.asarray(seg_colors[slot_label][:3], dtype=np.float32) * 255.0
                visual[seg_mask == seg_id] = np.clip(color, 0, 255).astype(np.uint8)
            return Image.fromarray(visual, "RGB")

        left = colorize_segmentation(front_seg)
        right = colorize_segmentation(back_seg)
        grid = Image.new("RGB", (left.width + right.width, max(left.height, right.height)))
        grid.paste(left, (0, 0))
        grid.paste(right, (left.width, 0))
        grid.save(os.path.join(audit_dir, "stage3_01_unified_masks.png"))
        return front_seg, back_seg, seg_labels, seg_colors

    def _remove_background(self, image):
        rgba = np.asarray(image.convert("RGBA"))
        try:
            from rembg import remove, new_session
            result = remove(rgba, session=new_session("u2net"))
            result = np.asarray(result)
        except Exception as err:
            print(f"[2.5A] Background-removal warning; using adaptive border segmentation: {err}", flush=True)
            rgb = rgba[:, :, :3].astype(np.float32)
            h, w = rgb.shape[:2]
            border = np.concatenate((rgb[0, :, :], rgb[-1, :, :], rgb[:, 0, :], rgb[:, -1, :]), axis=0)
            median = np.median(border, axis=0)
            dist = np.linalg.norm(rgb - median, axis=2)
            thresh = max(18.0, min(42.0, float(np.percentile(np.linalg.norm(border - median, axis=1), 95)) * 2.2))
            alpha = np.where(dist > thresh, 255, 0).astype(np.uint8)
            result = np.dstack((rgb.astype(np.uint8), alpha))
        if result.ndim == 2:
            alpha = result
        elif result.shape[2] == 4:
            alpha = result[:, :, 3]
        else:
            alpha = np.any(result[:, :, :3] < 250, axis=2).astype(np.uint8) * 255
        return np.dstack((result[:, :, :3], alpha))
