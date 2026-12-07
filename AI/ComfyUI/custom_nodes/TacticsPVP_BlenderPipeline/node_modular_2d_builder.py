import gc, json, pathlib, re, shutil, cv2
import numpy as np
import torch
from PIL import Image
from typing import Any, cast

ART_ROOT = pathlib.Path(r"J:\TacticsPVP_Art")
TEMPLATES_DIR = ART_ROOT / "Characters" / "02_Master_Rigs"
CONCEPTS_DIR = ART_ROOT / "Characters" / "03_WIP"
_V_CACHE: dict[str, Any] = {"fl_proc": None, "fl_model": None}
_NLP_MODEL: Any = None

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
			cast(Any, PretrainedConfig).forced_bos_token_id = None
		if not hasattr(PreTrainedTokenizerBase, "additional_special_tokens"):
			cast(Any, PreTrainedTokenizerBase).additional_special_tokens = property(
				lambda self: list(self.special_tokens_map.get("additional_special_tokens", ()))
			)
		dev = "cuda" if torch.cuda.is_available() else "cpu"
		dtype = torch.float16 if dev == "cuda" else torch.float32
		mid = "microsoft/Florence-2-base-ft"
		_V_CACHE["fl_proc"] = AutoProcessor.from_pretrained(mid, trust_remote_code=True)
		_V_CACHE["fl_model"] = cast(Any, AutoModelForCausalLM.from_pretrained(
			mid, dtype=dtype, attn_implementation="eager", trust_remote_code=True
		)).to(dev).eval()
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
		sq_im = pil_im.resize((768, 768), Image.Resampling.BILINEAR)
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

def _clean_character_description(description):
	description = (description or "").strip()
	return re.split(r"eroticism and sensuality", description, maxsplit=1, flags=re.IGNORECASE)[0].strip(" \t\r\n,.;")

def _extract_visual_parts(description, character_class="", gender=""):
	global _NLP_MODEL
	clean_description = re.sub(r"\s+", " ", description or "").strip(" \t\r\n,.;")
	if _NLP_MODEL is None:
		import spacy
		_NLP_MODEL = spacy.load("en_core_web_sm")
	nlp = _NLP_MODEL
	segments = []
	for segment in clean_description.split(","):
		segment = re.sub(r"(?<=[a-zA-Z])-(?=[a-zA-Z])", " ", segment)
		segment = re.split(
			r"\b(?:revealing|above|down|from|in)\b",
			segment,
			maxsplit=1,
			flags=re.IGNORECASE,
		)[0].strip(" \t\r\n,.;")
		if segment:
			segments.append(segment)
	nlp_description = ". ".join(segments)
	doc = nlp(nlp_description)
	identity_tokens = {
		token.casefold()
		for token in re.findall(r"[^\W_]+", f"{character_class} {gender}")
	}
	visual_parts = []
	seen = set()
	for chunk in doc.noun_chunks:
		root = chunk.root
		if root.pos_ != "NOUN" or not root.is_alpha or len(root.text) < 4:
			continue
		if root.text.casefold() in identity_tokens:
			continue
		modifier = max(
			(
				token for token in root.children
				if token.dep_ in ("compound", "amod")
				and token.i < root.i
				and token.text.casefold() not in identity_tokens
			),
			key=lambda token: token.i,
			default=None,
		)
		label = f"{modifier.text.lower()} {root.text.lower()}" if modifier else root.text.lower()
		key = label.casefold()
		if key not in seen:
			visual_parts.append(label)
			seen.add(key)
	filtered_parts = []
	for label in visual_parts:
		pattern = rf"(?<![A-Za-z0-9_]){re.escape(label)}(?![A-Za-z0-9_])"
		if not any(
			len(longer) > len(label)
			and re.search(pattern, longer, flags=re.IGNORECASE)
			for longer in visual_parts
		):
			filtered_parts.append(label)
	visual_parts = filtered_parts
	return visual_parts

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
	CATEGORY = "TacticsPVP/2D"

	def run(self, classe, genero, template_arquivo, forca_template, descricao_personagem, regras_fixas_tela="", priorizar_da_referencia="", template_base=None, imagem_referencia=None):
		c_clean = re.sub(r"[^A-Za-z0-9_]", "", classe or "Base") or "Base"
		tpl_tensor = template_base if template_base is not None else _load_template_tensor(template_arquivo)
		_, h, w, _ = map(int, tpl_tensor.shape)
		raw_ref = _describe_outfit_reference(imagem_referencia) if imagem_referencia is not None else ""
		ref_details = _extract_reference_details(raw_ref, descricao_personagem, regras_fixas_tela, priorizar_da_referencia)
		prompt = _join_prompt(descricao_personagem, ref_details, (regras_fixas_tela or "").strip())
		canny_t, mask_t = _extract_canny_and_hair_mask(tpl_tensor)
		return (prompt, canny_t, tpl_tensor, mask_t, float(forca_template), w, h, f"{c_clean}|{genero}|{descricao_personagem.strip()}")

class TacticsBilateralSymmetry2D:
	@classmethod
	def INPUT_TYPES(cls):
		return {"required": {
			"character_sheet": ("IMAGE",),
			"ativar_simetria": ("BOOLEAN", {"default": True}),
		}}

	RETURN_TYPES = ("IMAGE",)
	RETURN_NAMES = ("character_sheet_simetrico",)
	FUNCTION = "apply"
	CATEGORY = "TacticsPVP/2D"

	def apply(self, character_sheet, ativar_simetria=True):
		if not ativar_simetria:
			return (character_sheet,)

		source = character_sheet.detach().cpu().numpy()
		result = source.copy()
		_, _, width, _ = source.shape
		boundaries = (0, width // 3, 2 * width // 3, width)

		for batch_index in range(source.shape[0]):
			for panel_index in (0, 2):
				start, end = boundaries[panel_index:panel_index + 2]
				panel = result[batch_index, :, start:end, :]
				rgb = source[batch_index, :, start:end, :3].astype(np.float32) * 255.0
				edges = np.concatenate((rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]), axis=0)
				bg_median = np.median(edges, axis=0)
				foreground_x = np.where(np.linalg.norm(rgb - bg_median, axis=2) > 14.0)[1]
				if foreground_x.size == 0:
					continue

				cx = (int(foreground_x.min()) + int(foreground_x.max())) // 2
				right_x = np.arange(cx + 1, end - start)
				if right_x.size == 0:
					continue
				mirrored_x = np.clip(2 * cx - right_x, 0, end - start - 1)
				original = panel[:, right_x, :].copy()
				mirrored = panel[:, mirrored_x, :]
				blend = np.clip((right_x - cx) / 4.0, 0.0, 1.0)[None, :, None]
				panel[:, right_x, :] = original * (1.0 - blend) + mirrored * blend

		output = torch.from_numpy(result).to(device=character_sheet.device, dtype=character_sheet.dtype)
		return (output,)


class TacticsExportCharacter2D:
	@classmethod
	def INPUT_TYPES(cls):
		return {
			"required": {
				"meta_personagem": ("STRING", {"forceInput": True}),
				"character_sheet": ("IMAGE",),
				"aprovar_exportacao": ("BOOLEAN", {"default": False}),
			},
			"optional": {
				"character_description": ("STRING", {"forceInput": True, "default": ""}),
			},
		}

	RETURN_TYPES = ("STRING", "STRING", "IMAGE")
	RETURN_NAMES = ("status_saida", "concept_full_path", "concept_full_image")
	OUTPUT_NODE = True
	FUNCTION = "export"
	CATEGORY = "TacticsPVP/2D"

	@classmethod
	def IS_CHANGED(cls, **kwargs):
		del kwargs
		return float("nan")

	def export(self, meta_personagem, character_sheet, aprovar_exportacao=False, character_description=""):
		parts = (meta_personagem or "Base|F|").split("|", 2)
		c = re.sub(r"[^A-Za-z0-9_]", "", parts[0].strip()) or "Base"
		g = re.sub(r"[^A-Za-z0-9_]", "", parts[1].strip()) if len(parts) > 1 else "F"
		meta_description = parts[2].strip() if len(parts) > 2 else ""
		desc = _clean_character_description(character_description or meta_description)
		stage_dir = ART_ROOT / "AI" / "ComfyUI" / "output" / "_audit_2d"
		shutil.rmtree(stage_dir, ignore_errors=True)
		stage_dir.mkdir(parents=True, exist_ok=True)
		arr = _to_u8(character_sheet)
		Image.fromarray(arr, "RGB").save(stage_dir / "stage1_01_character_sheet_preview.png")
		(stage_dir / "stage1_02_meta_report.json").write_text(json.dumps({"class": c, "gender": g, "desc": desc}, ensure_ascii=False), encoding="utf-8")
		
		out_dir = CONCEPTS_DIR / f"{c}_{g}"
		full_path = out_dir / f"Concept_Full_{c}_{g}.png"
		
		if bool(aprovar_exportacao):
			out_dir.mkdir(parents=True, exist_ok=True)
			Image.fromarray(arr, "RGB").save(full_path)
			(out_dir / "prompt_3d.txt").write_text(f"3D stylized anime game character model of {c} ({g}), {desc}, clean quad topology, symmetrical pose matching template, unlit flat PBR textures, game-ready asset", encoding="utf-8")
			manifest = {"character": f"{c}_{g}", "class": c, "gender": g, "resolution": [int(arr.shape.__getitem__(1)), int(arr.shape.__getitem__(0))], "character_description": desc, "visual_parts": _extract_visual_parts(desc, c, g), "files": {"concept_full": full_path.name, "prompt_3d": "prompt_3d.txt"}}
			(out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
			return {"ui": {"status": [f"EXPORTADO: {out_dir}"]}, "result": (str(out_dir), str(full_path), character_sheet)}
		else:
			return {"ui": {"status": ["AGUARDANDO_APROVACAO_2D (Marque aprovar_exportacao=True para salvar em 03_WIP)"]}, "result": ("AGUARDANDO_APROVACAO_2D", "", character_sheet)}


from aiohttp import web
import server
if hasattr(server.PromptServer, "instance"):
	@server.PromptServer.instance.routes.post("/tactics/export_2d_package")
	async def api_export_2d_package(request):
		del request
		stage_dir = ART_ROOT / "AI" / "ComfyUI" / "output" / "_audit_2d"
		img_p, meta_p = stage_dir / "stage1_01_character_sheet_preview.png", stage_dir / "stage1_02_meta_report.json"
		if not img_p.exists():
			return web.json_response({"ok": False, "message": "Nenhuma imagem 2D em cache."})
		meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.exists() else {"class": "Base", "gender": "F", "desc": ""}
		c, g, desc = meta.get("class", "Base"), meta.get("gender", "F"), _clean_character_description(meta.get("desc", ""))
		out_dir = CONCEPTS_DIR / f"{c}_{g}"
		out_dir.mkdir(parents=True, exist_ok=True)
		im = Image.open(img_p).convert("RGB")
		arr = np.array(im, dtype=np.uint8)
		full_p = out_dir / f"Concept_Full_{c}_{g}.png"
		im.save(full_p)
		(out_dir / "prompt_3d.txt").write_text(f"3D stylized anime game character model of {c} ({g}), {desc}, clean quad topology, symmetrical pose matching template, unlit flat PBR textures, game-ready asset", encoding="utf-8")
		manifest = {"character": f"{c}_{g}", "class": c, "gender": g, "resolution": [int(arr.shape.__getitem__(1)), int(arr.shape.__getitem__(0))], "character_description": desc, "visual_parts": _extract_visual_parts(desc, c, g), "files": {"concept_full": full_p.name, "prompt_3d": "prompt_3d.txt"}}
		(out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
		return web.json_response({"ok": True, "message": f"Exportado Concept_Full: {out_dir}"})

WEB_DIRECTORY = "./web"
NODE_CLASS_MAPPINGS = {"TacticsCharacterSheet2D": TacticsCharacterSheet2D, "TacticsBilateralSymmetry2D": TacticsBilateralSymmetry2D, "TacticsExportCharacter2D": TacticsExportCharacter2D}
NODE_DISPLAY_NAME_MAPPINGS = {
	"TacticsCharacterSheet2D": "Gerador 2D Modular & Referencias",
	"TacticsBilateralSymmetry2D": "16b. Simetria Bilateral (Frente/Costas)",
	"TacticsExportCharacter2D": "18. Exportar Pacote 2D->3D"
}





