import gc, json, pathlib, re, cv2
import numpy as np
import torch
from PIL import Image
from scipy import ndimage

ART_ROOT = pathlib.Path(r"J:\TacticsPVP_Art")
TEMPLATES_DIR = ART_ROOT / "Characters" / "02_Master_Rigs"
CONCEPTS_DIR = ART_ROOT / "Characters" / "03_WIP"
_V_CACHE = {"fl_proc": None, "fl_model": None}

def _list_available_templates():
    TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    exts = {".png", ".jpg", ".jpeg", ".webp"}
    files = sorted(f.name for f in TEMPLATES_DIR.iterdir() if f.is_file() and f.suffix.lower() in exts)
    return files if files else ["NENHUM_TEMPLATE_ENCONTRADO.png"]

def _load_template_tensor(filename: str):
    tpl_path = TEMPLATES_DIR / filename
    if not tpl_path.exists():
        raise FileNotFoundError(f"Template nao encontrado em: {tpl_path}")
    im = Image.open(tpl_path).convert("RGB")
    w, h = (im.width // 16) * 16, (im.height // 16) * 16
    if (w, h) != im.size and w > 0 and h > 0:
        im = im.resize((w, h), Image.Resampling.LANCZOS)
    return torch.from_numpy(np.asarray(im, dtype=np.float32) / 255.0).unsqueeze(0)

def _unload_vision_models():
    _V_CACHE["fl_proc"] = None
    _V_CACHE["fl_model"] = None
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

def _get_florence():
    if _V_CACHE["fl_model"] is None:
        from transformers import AutoModelForCausalLM, AutoProcessor, PreTrainedTokenizerBase, PretrainedConfig
        if not hasattr(PretrainedConfig, "forced_bos_token_id"):
            PretrainedConfig.forced_bos_token_id = None
        if not hasattr(PreTrainedTokenizerBase, "additional_special_tokens"):
            PreTrainedTokenizerBase.additional_special_tokens = property(
                lambda self: list(self.special_tokens_map.get("additional_special_tokens", ()))
            )
        dev = "cuda" if torch.cuda.is_available() else "cpu"
        dtype = torch.float16 if dev == "cuda" else torch.float32
        mid = "microsoft/Florence-2-base-ft"
        _V_CACHE["fl_proc"] = AutoProcessor.from_pretrained(mid, trust_remote_code=True)
        _V_CACHE["fl_model"] = AutoModelForCausalLM.from_pretrained(
            mid, dtype=dtype, attn_implementation="eager", trust_remote_code=True
        ).to(dev).eval()
    return _V_CACHE["fl_proc"], _V_CACHE["fl_model"]

def _to_u8(t):
    x = t.squeeze(0) if t.ndim == 4 else t
    return (x.cpu().numpy() * 255).clip(0, 255).astype(np.uint8)

def _describe_outfit_reference(ref_t):
    if ref_t is None:
        return ""
    a = _to_u8(ref_t)
    if np.std(a.astype(np.float32)) < 8.0:
        return ""
    try:
        proc, model = _get_florence()
        dev = next(model.parameters()).device
        dtype = next(model.parameters()).dtype
        pil_im = Image.fromarray(a).convert("RGB")
        sq_im = pil_im.resize((768, 768), Image.BILINEAR)
        task = "<MORE_DETAILED_CAPTION>"
        inputs = proc(text=task, images=sq_im, return_tensors="pt").to(dev, dtype)
        with torch.no_grad():
            gen_ids = model.generate(input_ids=inputs["input_ids"], pixel_values=inputs["pixel_values"], max_new_tokens=180, num_beams=3)
        decoded = proc.batch_decode(gen_ids, skip_special_tokens=False)
        raw = decoded.__getitem__(0) if isinstance(decoded, (list, tuple)) else decoded
        parsed = proc.post_process_generation(raw, task=task, image_size=pil_im.size)
        cap = parsed.get(task, "")
        ban = r"\b(sword|rapier|blade|weapon|dagger|staff|bow|shield|holding|crossed|action pose|dynamic pose|fighting stance|combat stance|battle stance|guard|martial arts|raised arms|raised hands|raised fists|clenched fists|bent elbows|bent knees|punching|kicking|jumping|running|crouching|kneeling|sitting|leaning|turning|looking to the side|looking left|looking right|looking back|side view|three-quarter|profile|white background|gray background|gradient background|shadows|lighting|dramatic lighting)\b"
        clean = re.sub(r"\s+", " ", re.sub(ban, "", cap, flags=re.IGNORECASE)).strip(" ,.")
        _unload_vision_models()
        return clean
    except Exception:
        _unload_vision_models()
        return ""

def _extract_canny_and_hair_mask(im_t, low=25, high=75):
    a = _to_u8(im_t)
    h, w = a.shape[:2]
    bg = np.median(np.vstack([a[0, :], a[-1, :], a[:, 0], a[:, -1]]), axis=0)
    dist = np.linalg.norm(a.astype(np.float32) - bg, axis=2)
    fg = (dist > 12.0).astype(np.uint8) * 255
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    canvas = np.zeros_like(fg)
    contours, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(canvas, contours, -1, 255, thickness=3)
    gray = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    inner = cv2.Canny(cv2.GaussianBlur(gray, (3, 3), 0), low, high)
    inner = cv2.bitwise_and(inner, fg)
    combined = np.maximum(canvas, inner)

    ys, _ = np.where(fg > 0)
    if len(ys) > 0:
        y_top = int(ys.min())
        y_bot = int(ys.max())
        char_h = max(y_bot - y_top, 1)
        cw = w // 3
        for col in range(3):
            x0, x1 = col * cw, (w if col == 2 else (col + 1) * cw)
            _, sxs = np.where(fg[:, x0:x1] > 0)
            if len(sxs) == 0:
                continue
            cx = x0 + int(np.median(sxs))
            half_w = int(cw * 0.22)
            rx0, rx1 = max(x0, cx - half_w), min(x1, cx + half_w)
            ry0 = max(0, y_top - 4)
            ry1 = min(h, y_top + int(char_h * 0.16))
            combined[ry0:ry1, rx0:rx1] = 0

    ctrl_mask = np.ones((h, w), dtype=np.float32)
    rgb = np.stack([combined, combined, combined], axis=-1).astype(np.float32) / 255.0
    return torch.from_numpy(rgb).unsqueeze(0), torch.from_numpy(ctrl_mask).unsqueeze(0)

def _join_prompt(*parts):
    return ", ".join(p.strip(" ,.") for p in parts if p and p.strip(" ,."))

def _extract_reference_details(ref_text: str, user_desc: str, fixed_rules: str, priority_terms: str = "") -> str:
    if not ref_text:
        return ""
    clauses = [c.strip(" ,.") for c in re.split(r"[,;.]", ref_text) if c.strip(" ,.")]
    priority = set(re.findall(r"[a-z]{3,}", (priority_terms or "").lower()))
    if priority:
        matched = [cl for cl in clauses if set(re.findall(r"[a-z]{3,}", cl.lower())) & priority]
        return "matching reference visual design details: " + ", ".join(matched) if matched else ""
    existing = set(re.findall(r"[a-z]{4,}", f"{user_desc} {fixed_rules}".lower()))
    unseen = [cl for cl in clauses if not (set(re.findall(r"[a-z]{4,}", cl.lower())) & existing)]
    return ", ".join(unseen) if unseen else ""

class TacticsCharacterSheet2D:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "classe": ("STRING", {"default": "Lutador"}),
                "genero": (["F", "M", "N"], {"default": "F"}),
                "template_arquivo": (_list_available_templates(),),
                "forca_template": ("FLOAT", {"default": 0.80, "min": 0.0, "max": 1.0, "step": 0.01}),
                "descricao_personagem": ("STRING", {"multiline": True, "default": ""}),
            },
            "optional": {
                "regras_fixas_tela": ("STRING", {"forceInput": True, "default": ""}),
                "priorizar_da_referencia": ("STRING", {"forceInput": True, "default": ""}),
                "template_base": ("IMAGE",),
                "imagem_referencia": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("STRING", "IMAGE", "IMAGE", "MASK", "FLOAT", "INT", "INT", "STRING")
    RETURN_NAMES = ("prompt_2d", "canny_template", "template_preview", "control_mask", "forca_canny", "largura", "altura", "meta_personagem")
    FUNCTION = "run"
    CATEGORY = "Tactics-PvP/2D"

    def run(self, classe, genero, template_arquivo, forca_template, descricao_personagem, regras_fixas_tela="", priorizar_da_referencia="", template_base=None, imagem_referencia=None):
        c_clean = re.sub(r"[^A-Za-z0-9_]", "", classe or "Base") or "Base"
        tpl_tensor = template_base if template_base is not None else _load_template_tensor(template_arquivo)
        _, h, w, _ = map(int, tpl_tensor.shape)
        raw_ref = _describe_outfit_reference(imagem_referencia) if imagem_referencia is not None else ""
        ref_details = _extract_reference_details(raw_ref, descricao_personagem, regras_fixas_tela, priorizar_da_referencia)
        prompt = _join_prompt(descricao_personagem, ref_details, (regras_fixas_tela or "").strip())
        canny_t, mask_t = _extract_canny_and_hair_mask(tpl_tensor)
        return (prompt, canny_t, tpl_tensor, mask_t, float(forca_template), w, h, f"{c_clean}|{genero}|{descricao_personagem.strip()}")

class TacticsExportCharacter2D:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"meta_personagem": ("STRING", {"forceInput": True}), "character_sheet": ("IMAGE",), "aprovar_exportacao": ("BOOLEAN", {"default": False})}}

    RETURN_TYPES = ("STRING", "STRING", "IMAGE")
    RETURN_NAMES = ("status_saida", "concept_full_path", "concept_full_image")
    OUTPUT_NODE = True
    FUNCTION = "export"
    CATEGORY = "Tactics-PvP/2D"

    @classmethod
    def IS_CHANGED(cls, **kwargs):
        return float("nan")

    def export(self, meta_personagem, character_sheet, aprovar_exportacao=False):
        parts = (meta_personagem or "Base|F|").split("|", 2)
        c = re.sub(r"[^A-Za-z0-9_]", "", parts[0].strip()) or "Base"
        g = re.sub(r"[^A-Za-z0-9_]", "", parts[1].strip()) if len(parts) > 1 else "F"
        desc = parts[2].strip() if len(parts) > 2 else ""
        stage_dir = ART_ROOT / "AI" / "ComfyUI" / "output" / "_2d_stage"
        stage_dir.mkdir(parents=True, exist_ok=True)
        Image.fromarray(_to_u8(character_sheet), "RGB").save(stage_dir / "_last_preview.png")
        (stage_dir / "_last_meta.json").write_text(__import__("json").dumps({"class": c, "gender": g, "desc": desc}), encoding="utf-8")
        
        out_dir = CONCEPTS_DIR / f"{c}_{g}"
        out_dir.mkdir(parents=True, exist_ok=True)
        arr = _to_u8(character_sheet)
        full_path = out_dir / f"Concept_Full_{c}_{g}.png"
        Image.fromarray(arr, "RGB").save(full_path)
        (out_dir / "prompt_3d.txt").write_text(f"3D stylized anime game character model of {c} ({g}), {desc}, clean quad topology, symmetrical pose matching template, unlit flat PBR textures, game-ready asset", encoding="utf-8")
        manifest = {"character": f"Char_{c}_{g}", "class": c, "gender": g, "resolution": [int(arr.shape.__getitem__(1)), int(arr.shape.__getitem__(0))], "files": {"concept_full": full_path.name, "prompt_3d": "prompt_3d.txt"}}
        (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        
        status_msg = f"EXPORTADO: {out_dir}" if aprovar_exportacao else "PRONTO_EM_CACHE_2D"
        return {"ui": {"status": [status_msg]}, "result": (str(out_dir), str(full_path), character_sheet)}


from aiohttp import web
import server
if hasattr(server.PromptServer, "instance"):
    @server.PromptServer.instance.routes.post("/tactics/export_2d_package")
    async def api_export_2d_package(request):
        stage_dir = ART_ROOT / "AI" / "ComfyUI" / "output" / "_2d_stage"
        img_p, meta_p = stage_dir / "_last_preview.png", stage_dir / "_last_meta.json"
        if not img_p.exists():
            return web.json_response({"ok": False, "message": "Nenhuma imagem 2D em cache."})
        meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.exists() else {"class": "Base", "gender": "F", "desc": ""}
        c, g, desc = meta.get("class", "Base"), meta.get("gender", "F"), meta.get("desc", "")
        out_dir = CONCEPTS_DIR / f"{c}_{g}"
        out_dir.mkdir(parents=True, exist_ok=True)
        im = Image.open(img_p).convert("RGB")
        arr = np.array(im, dtype=np.uint8)
        full_p = out_dir / f"Concept_Full_{c}_{g}.png"
        im.save(full_p)
        return web.json_response({"ok": True, "message": f"Exportado Concept_Full: {out_dir}"})

WEB_DIRECTORY = "./web"
NODE_CLASS_MAPPINGS = {"TacticsCharacterSheet2D": TacticsCharacterSheet2D, "TacticsExportCharacter2D": TacticsExportCharacter2D}
NODE_DISPLAY_NAME_MAPPINGS = {
    "TacticsCharacterSheet2D": "01. Tactics 2D Character Sheet Builder",
    "TacticsExportCharacter2D": "02. Tactics 2D Concept Exporter"
}





