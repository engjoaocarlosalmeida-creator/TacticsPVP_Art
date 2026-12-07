import io, os, json, zipfile, subprocess, tempfile, shutil, colorsys, numpy as np, cv2
from PIL import Image
from scipy.ndimage import distance_transform_edt
from scipy.spatial import KDTree
import onnxruntime as ort

BLENDER_EXE = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
PAINT_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_scripts", "paint_2x_views_V01.py")
SEGFORMER_ONNX = r"J:\TacticsPVP_Art\AI\ComfyUI\models\onnx\segformer_b2_clothes.onnx"
_SEGFORMER_SESSION = None

def _delight_albedo(rgb, alpha):
	# De-lighting suave em espaco LAB: neutraliza sombras projetadas (ex.: queixo no pescoco) preservando cores e desgaste
	lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
	L = lab[:, :, 0]
	m = alpha.astype(np.float32)
	blur_L = cv2.GaussianBlur(L * m, (0, 0), 28.0) / np.maximum(cv2.GaussianBlur(m, (0, 0), 28.0), 1e-3)
	target_L = float(np.percentile(L[alpha], 62)) if np.any(alpha) else 140.0
	corr = np.clip(target_L - blur_L, -22.0, 38.0) * 0.55
	lab[:, :, 0] = np.clip(L + corr * m, 18.0, 245.0)
	return cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2RGB)

def _load_2x_view(path):
	im = Image.open(path).convert("RGBA")
	arr = np.array(im, dtype=np.uint8)
	alpha_channel = arr[:, :, 3]
	alpha = alpha_channel > 128
	rgb_clean = _delight_albedo(arr[:, :, :3], alpha)
	ys, xs = np.where(alpha)
	if len(ys) == 0:
		return rgb_clean, alpha_channel, (0.0, float(arr.shape.__getitem__(1)), 0.0, float(arr.shape.__getitem__(0)))
	return rgb_clean, alpha_channel, (float(xs.min()), float(xs.max()), float(ys.min()), float(ys.max()))

def _run_segformer_parsing(rgb_u8, alpha_u8, audit_vis_path):
	global _SEGFORMER_SESSION
	if _SEGFORMER_SESSION is None:
		_SEGFORMER_SESSION = ort.InferenceSession(SEGFORMER_ONNX, providers=["CPUExecutionProvider"])
	resized = cv2.resize(rgb_u8, (512, 512), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0
	mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
	std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
	input_tensor = ((resized - mean) / std).transpose(2, 0, 1)[None, ...].astype(np.float32)
	logits = _SEGFORMER_SESSION.run(None, {_SEGFORMER_SESSION.get_inputs()[0].name: input_tensor})[0]
	logits_arr = np.asarray(logits, dtype=np.float32)
	cls_small = np.argmax(logits_arr[0], axis=0).astype(np.uint8)
	sem_map = cv2.resize(cls_small, (rgb_u8.shape[1], rgb_u8.shape[0]), interpolation=cv2.INTER_NEAREST)
	sem_map[alpha_u8 <= 128] = 0
	colors = np.array([
		[0, 0, 0], [255, 0, 0], [255, 128, 0], [255, 255, 0], [128, 255, 0],
		[0, 255, 0], [0, 255, 128], [0, 255, 255], [0, 128, 255], [0, 0, 255],
		[128, 0, 255], [255, 0, 255], [255, 0, 128], [128, 64, 0], [128, 128, 0],
		[64, 128, 0], [0, 128, 128], [64, 0, 128]
	], dtype=np.uint8)
	Image.fromarray(colors[sem_map.astype(np.intp)], "RGB").save(audit_vis_path)
	return sem_map

def _map_segformer_to_material_groups(sem_map):
	mapped = np.full(sem_map.shape, 255, dtype=np.uint8)
	mapped[np.isin(sem_map, (11, 12, 13, 14, 15))] = 0
	mapped[np.isin(sem_map, (1, 2))] = 1
	mapped[np.isin(sem_map, (4, 7, 17))] = 2
	mapped[np.isin(sem_map, (5, 6, 8, 9, 10))] = 3
	return mapped

def _parse_obj_tri_material_groups(obj_path, tri_count):
	current = -1
	groups = []
	ordered_materials = []
	with open(obj_path, "r", encoding="utf-8", errors="replace") as f:
		for line in f:
			parts = line.strip().split()
			if len(parts) > 1 and parts[0] == "usemtl" and parts[1] not in ordered_materials:
				ordered_materials.append(parts[1])
	mat_name_to_id = {name: idx for idx, name in enumerate(ordered_materials)}
	with open(obj_path, "r", encoding="utf-8", errors="replace") as f:
		for line in f:
			parts = line.strip().split()
			if not parts:
				continue
			if parts[0] == "usemtl":
				name = parts[1].strip() if len(parts) > 1 else ""
				current = mat_name_to_id.get(name, -1)
			elif parts[0] == "f" and len(parts) >= 4:
				fan_count = len(parts) - 3
				groups.extend([current] * fan_count)
	return (groups + [-1] * tri_count)[:tri_count], ordered_materials

def slice_and_upscale_views(concept_sheet_path_or_dir, output_dir=None):
	"""
	Slices a Concept_Full sheet (typically 3 views side-by-side: Front, Side/Left, Back) or processes
	an existing directory of views, upscales the 'front' and 'back' views,
	and saves input_*_2x.png into output_dir. Returns output_dir.
	"""
	if not concept_sheet_path_or_dir:
		return None
	
	# Determine if input is a directory or a concept sheet image file
	if os.path.isdir(concept_sheet_path_or_dir):
		src_dir = concept_sheet_path_or_dir
		out_dir = output_dir if output_dir else src_dir
		os.makedirs(out_dir, exist_ok=True)
		# Check if already has 2x views
		has_2x = all(os.path.exists(os.path.join(src_dir, f"input_{k}_2x.png")) for k in ("front", "back"))
		if has_2x:
			if src_dir != out_dir:
				for k in ("front", "back"):
					shutil.copy2(os.path.join(src_dir, f"input_{k}_2x.png"), os.path.join(out_dir, f"input_{k}_2x.png"))
			return out_dir
		# Otherwise copy/upscale from src_dir
		sheet_path = None
		for cand in ("Concept_Full.png", "concept_sheet.png"):
			cp = os.path.join(src_dir, cand)
			if os.path.exists(cp):
				sheet_path = cp
				break
		if not sheet_path:
			# Look for any png
			for f in os.listdir(src_dir):
				if f.lower().endswith(".png") and not f.startswith("input_"):
					sheet_path = os.path.join(src_dir, f)
					break
		if not sheet_path:
			return src_dir
	else:
		sheet_path = concept_sheet_path_or_dir
		default_hy = r"J:\TacticsPVP_Art\AI\ComfyUI\output\hunyuan3d"
		out_dir = output_dir if output_dir else (default_hy if os.path.isdir(default_hy) else os.path.dirname(sheet_path))
		os.makedirs(out_dir, exist_ok=True)

	if os.path.exists(sheet_path) and os.path.isfile(sheet_path):
		im = Image.open(sheet_path).convert("RGBA")
		w, h = im.size
		# Concept sheets typically have 3 columns (Front, Side, Back) or similar
		col_w = w // 3
		views_dict = {
			"front": im.crop((0, 0, col_w, h)),
			"back": im.crop((2 * col_w, 0, w, h))
		}
		try:
			from rembg import remove as remove_background
		except ImportError:
			remove_background = None
		for k, vimg in views_dict.items():
			arr_v = np.array(vimg.convert("RGBA"), dtype=np.uint8)
			if remove_background is not None:
				cutout = remove_background(vimg.convert("RGBA"))
				if isinstance(cutout, Image.Image):
					cutout_rgba = cutout.convert("RGBA")
				elif isinstance(cutout, bytes):
					cutout_rgba = Image.open(io.BytesIO(cutout)).convert("RGBA")
				elif isinstance(cutout, np.ndarray):
					cutout_rgba = Image.fromarray(cutout).convert("RGBA")
				else:
					raise TypeError(f"Unsupported rembg output type: {type(cutout).__name__}")
				alpha_mask = np.array(cutout_rgba, dtype=np.uint8)[:, :, 3]
			else:
				border_pixels = np.concatenate([
					arr_v[0, :, :3],
					arr_v[-1, :, :3],
					arr_v[:, 0, :3],
					arr_v[:, -1, :3]
				], axis=0)
				bg = np.median(border_pixels, axis=0)
				color_dist = np.sqrt(np.sum((arr_v[:, :, :3].astype(np.float32) - bg.astype(np.float32)) ** 2, axis=-1))
				alpha_mask = np.where(color_dist > 28.0, 255, 0).astype(np.uint8)
			kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
			alpha_mask = cv2.morphologyEx(alpha_mask, cv2.MORPH_CLOSE, kernel)
			alpha_mask = cv2.erode(alpha_mask, np.ones((3, 3), np.uint8), iterations=1)
			arr_v[:, :, 3] = alpha_mask
			vimg_rgba = Image.fromarray(arr_v, "RGBA")

			# 2X upscale using Lanczos
			uw, uh = vimg_rgba.width * 2, vimg_rgba.height * 2
			up_img = vimg_rgba.resize((uw, uh), Image.Resampling.LANCZOS)
			up_arr = np.array(up_img, dtype=np.uint8)
			up_arr[:, :, 3] = cv2.erode(up_arr[:, :, 3], np.ones((3, 3), np.uint8), iterations=2)
			out_path = os.path.join(out_dir, f"input_{k}_2x.png")
			Image.fromarray(up_arr, "RGBA").save(out_path)

	return out_dir


def paint_from_2x_views(mesh_path, views_2x_dir_or_sheet, character_name=None):
	print("[3.1] Preparing 2X views...", flush=True)
	if character_name is None:
		character_name = os.path.basename(os.path.dirname(os.path.abspath(mesh_path))).strip()
	if not isinstance(character_name, str):
		raise ValueError("character_name must be a non-empty character folder name")
	character_name = character_name.strip()
	if not character_name or os.path.basename(character_name) != character_name:
		raise ValueError("character_name must be a non-empty character folder name")
	character_dir = os.path.join(r"J:\TacticsPVP_Art\Characters\03_WIP", character_name)
	active_mesh = os.path.join(character_dir, os.path.basename(mesh_path))
	if not os.path.isfile(active_mesh):
		raise FileNotFoundError(f"Character mesh not found: {active_mesh}")
	mesh_path = active_mesh
	audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_paint"
	shutil.rmtree(audit_dir, ignore_errors=True)
	os.makedirs(audit_dir, exist_ok=True)
	views_2x_dir = slice_and_upscale_views(views_2x_dir_or_sheet, output_dir=audit_dir)
	if not views_2x_dir or not os.path.isdir(views_2x_dir):
		raise FileNotFoundError(f"Invalid 2X views directory: {views_2x_dir_or_sheet}")
	available_views = ["front", "back"]
	side_src_check_2x = os.path.join(views_2x_dir, "input_side_2x.png")
	side_src_check_nobg = os.path.join(views_2x_dir, "input_side_nobg.png")
	if os.path.exists(side_src_check_2x) or os.path.exists(side_src_check_nobg):
		available_views = ["front", "side", "back"]

	for index, k in enumerate(available_views, start=1):
		src = os.path.join(views_2x_dir, f"input_{k}_2x.png")
		if not os.path.exists(src):
			src = os.path.join(views_2x_dir, f"input_{k}_nobg.png")
		if not os.path.exists(src):
			raise FileNotFoundError(f"Missing {k} 2X cutout in {views_2x_dir}")
		shutil.copy2(src, os.path.join(audit_dir, f"stage1_{index:02d}_{k}.png"))
	stem = os.path.splitext(mesh_path).__getitem__(0)
	tex_png = stem + "_albedo2k.png"
	out_obj = stem + "_painted2x.obj"
	out_mtl = stem + "_painted2x.mtl"
	out_zip = stem + "_mesh_pack.zip"
	uv_obj_fd, uv_obj = tempfile.mkstemp(suffix=".obj")
	os.close(uv_obj_fd)
	uv_dump_fd, uv_dump = tempfile.mkstemp(suffix=".json")
	os.close(uv_dump_fd)
	cfg_file_fd, cfg_file = tempfile.mkstemp(suffix=".json")
	os.close(cfg_file_fd)
	try:
		ao_bake_path = os.path.splitext(active_mesh)[0] + "_ao_bake.png"
		json.dump({"input_mesh": active_mesh, "uv_obj": uv_obj, "dump_json": uv_dump, "apply_texture": False, "ao_bake_path": ao_bake_path}, open(cfg_file, "w", encoding="utf-8"))
		print("[3.2] Running Blender UV & triangle extraction...", flush=True)
		r1 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", PAINT_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
		if r1.returncode != 0 or not os.path.exists(uv_dump):
			raise RuntimeError(f"Falha UV dump:\n{r1.stderr}\n{r1.stdout}")
		stage3_obj = os.path.join(audit_dir, "stage3_01_uv_unwrapped.obj")
		shutil.copy2(uv_obj, stage3_obj)

		data = json.load(open(uv_dump, "r", encoding="utf-8"))
		b = data["bounds"]
		bx0, bx1 = b["min_x"], b["max_x"]
		by0, by1 = b["min_y"], b["max_y"]
		bz0, bz1 = b["min_z"], b["max_z"]
		bw = max(bx1 - bx0, 1e-4)
		bd = max(by1 - by0, 1e-4)
		bh = max(bz1 - bz0, 1e-4)

		views = {}
		for k in available_views:
			vp = os.path.join(views_2x_dir, f"input_{k}_2x.png")
			if not os.path.exists(vp):
				vp = os.path.join(views_2x_dir, f"input_{k}_nobg.png")
			views.__setitem__(k, _load_2x_view(vp))
		sem_maps = {}
		print("[3.3] Running SegFormer semantic parsing...", flush=True)
		audit_names_map = {
			"front": "stage2_01_front_parsing.png",
			"side": "stage2_02_side_parsing.png",
			"back": "stage2_03_back_parsing.png" if "side" in available_views else "stage2_02_back_parsing.png"
		}
		for index, k in enumerate(available_views, start=1):
			audit_name = f"stage2_{index:02d}_{k}_parsing.png"
			img_rgb, alpha_u8, _ = views[k]
			raw_sem_map = _run_segformer_parsing(img_rgb, alpha_u8, os.path.join(audit_dir, audit_name))
			sem_maps[k] = _map_segformer_to_material_groups(raw_sem_map)

		RES = 2048
		atlas = np.zeros((RES, RES, 3), dtype=np.float32)
		wsum = np.zeros((RES, RES, 1), dtype=np.float32)
		atlas_xyz = np.zeros((RES, RES, 3), dtype=np.float32)
		atlas_sem = np.zeros((RES, RES), dtype=np.uint8)
		sem_wsum = np.zeros((RES, RES), dtype=np.float32)
		atlas_mat_grp = np.full((RES, RES), -1, dtype=np.int16)
		atlas_mat_wsum = np.zeros((RES, RES), dtype=np.float32)
		max_extent = max(bw, bd, bh)
		z_eps = 0.008 * max_extent
		tris = data["tris"]
		tri_mat_group, ordered_materials = _parse_obj_tri_material_groups(stage3_obj, len(tris))
		hair_material_ids = {
			idx for idx, name in enumerate(ordered_materials)
			if "hair" in name.casefold()
		}

		def proj_view(vkey, weight_fn, coord_fn, depth_fn, block_hair_on_body=True):
			img, alpha_img, (x0, x1, y0, y1) = views.__getitem__(vkey)
			vw, vh = max(x1 - x0, 1.0), max(y1 - y0, 1.0)
			img_h, img_w = img.shape[:2]
			sem_map_img = sem_maps[vkey]
			use_back_hair_guard = bool(block_hair_on_body and vkey == "back")
			body_hair_mask_img = np.zeros((img_h, img_w), dtype=bool)
			if use_back_hair_guard:
				body_hair_mask_img = cv2.dilate((sem_map_img == 1).astype(np.uint8), np.ones((7, 7), np.uint8), iterations=1) > 0

			# 1. Build orthographic Z-buffer for this view
			z_buf = np.full((img_h, img_w), np.inf, dtype=np.float32)
			for t in data["tris"]:
				v0, v1, v2 = t["vs"]
				d0 = depth_fn(v0[0], v0[1], v0[2])
				d1 = depth_fn(v1[0], v1[1], v1[2])
				d2 = depth_fn(v2[0], v2[1], v2[2])

				c0 = coord_fn(v0[0], v0[1], v0[2])
				c1 = coord_fn(v1[0], v1[1], v1[2])
				c2 = coord_fn(v2[0], v2[1], v2[2])

				p0 = np.array([x0 + c0[0] * vw, y0 + c0[1] * vh], dtype=np.float32)
				p1 = np.array([x0 + c1[0] * vw, y0 + c1[1] * vh], dtype=np.float32)
				p2 = np.array([x0 + c2[0] * vw, y0 + c2[1] * vh], dtype=np.float32)

				min_x = max(0, int(min(p0[0], p1[0], p2[0])) - 1)
				max_x = min(img_w - 1, int(max(p0[0], p1[0], p2[0])) + 1)
				min_y = max(0, int(min(p0[1], p1[1], p2[1])) - 1)
				max_y = min(img_h - 1, int(max(p0[1], p1[1], p2[1])) + 1)

				if max_x < min_x or max_y < min_y:
					continue

				xs = np.arange(min_x, max_x + 1, dtype=np.float32)
				ys = np.arange(min_y, max_y + 1, dtype=np.float32)
				xx, yy = np.meshgrid(xs, ys)

				denom = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
				if abs(denom) < 1e-6:
					continue

				w0 = ((p1[1] - p2[1]) * (xx - p2[0]) + (p2[0] - p1[0]) * (yy - p2[1])) / denom
				w1 = ((p2[1] - p0[1]) * (xx - p2[0]) + (p0[0] - p2[0]) * (yy - p2[1])) / denom
				w2 = 1.0 - w0 - w1

				mask = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
				if not np.any(mask):
					continue

				z_pix = w0 * d0 + w1 * d1 + w2 * d2
				target_y = yy[mask].astype(np.int32)
				target_x = xx[mask].astype(np.int32)
				vals = z_pix[mask]
				np.minimum.at(z_buf, (target_y, target_x), vals)

			# 2. 3x3 minimum filter to prevent edge aliasing
			from scipy.ndimage import minimum_filter
			finite_mask = np.isfinite(z_buf)
			if np.any(finite_mask):
				max_val = np.max(z_buf[finite_mask]) + 1.0
				z_buf_filled_inf = np.where(finite_mask, z_buf, max_val)
				z_buf_filtered = minimum_filter(z_buf_filled_inf, size=3)
				z_buf_filtered = np.where(finite_mask, z_buf_filtered, np.inf)
			else:
				z_buf_filtered = z_buf

			# 3. Project triangles with occlusion test
			hand_material_ids = {
				idx for idx, name in enumerate(ordered_materials)
				if "hand" in name.casefold() or "arm" in name.casefold()
			}
			for ti, t in enumerate(data["tris"]):
				nx, ny, nz = t["n"]
				v0, v1, v2 = t["vs"]
				cx = (v0[0] + v1[0] + v2[0]) / 3.0
				cz = (v0[2] + v1[2] + v2[2]) / 3.0
				w = float(weight_fn(nx, ny, nz, cx, cz))
				if w <= 0.12:
					continue
				mat_grp = tri_mat_group[ti] if ti < len(tri_mat_group) else -1
				if vkey == "side" and mat_grp in hand_material_ids:
					continue

				u0, u1, u2 = t["us"]
				p0 = np.array([u0[0] * (RES - 1), (1.0 - u0[1]) * (RES - 1)], dtype=np.float32)
				p1 = np.array([u1[0] * (RES - 1), (1.0 - u1[1]) * (RES - 1)], dtype=np.float32)
				p2 = np.array([u2[0] * (RES - 1), (1.0 - u2[1]) * (RES - 1)], dtype=np.float32)

				px0, py0 = max(0, int(min(p0[0], p1[0], p2[0])) - 1), max(0, int(min(p0[1], p1[1], p2[1])) - 1)
				px1, py1 = min(RES - 1, int(max(p0[0], p1[0], p2[0])) + 1), min(RES - 1, int(max(p0[1], p1[1], p2[1])) + 1)
				if px1 <= px0 or py1 <= py0:
					continue

				src = np.array([[x0 + coord_fn(v[0], v[1], v[2]).__getitem__(0) * vw, y0 + coord_fn(v[0], v[1], v[2]).__getitem__(1) * vh] for v in (v0, v1, v2)], dtype=np.float32)
				dst = np.array([[p0[0], p0[1]], [p1[0], p1[1]], [p2[0], p2[1]]], dtype=np.float32)

				patch_w = px1 - px0 + 1
				patch_h = py1 - py0 + 1
				M = cv2.getAffineTransform(src, dst - np.array([px0, py0], dtype=np.float32))
				patch = cv2.warpAffine(img, M, (patch_w, patch_h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
				patch_alpha = cv2.warpAffine(alpha_img.astype(np.float32), M, (patch_w, patch_h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
				patch_sem = cv2.warpAffine(sem_map_img, M, (patch_w, patch_h), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
				patch_is_hair = None
				if use_back_hair_guard and mat_grp >= 0 and mat_grp not in hair_material_ids:
					patch_is_hair = cv2.warpAffine(body_hair_mask_img.astype(np.uint8), M, (patch_w, patch_h), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=0) > 0

				xs = np.arange(px0, px1 + 1, dtype=np.float32)
				ys = np.arange(py0, py1 + 1, dtype=np.float32)
				xx, yy = np.meshgrid(xs, ys)

				denom = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
				if abs(denom) < 1e-6:
					continue

				b0 = ((p1[1] - p2[1]) * (xx - p2[0]) + (p2[0] - p1[0]) * (yy - p2[1])) / denom
				b1 = ((p2[1] - p0[1]) * (xx - p2[0]) + (p0[0] - p2[0]) * (yy - p2[1])) / denom
				b2 = 1.0 - b0 - b1

				tri_mask = (b0 >= 0) & (b1 >= 0) & (b2 >= 0)
				if not np.any(tri_mask):
					continue

				wx = b0 * v0[0] + b1 * v1[0] + b2 * v2[0]
				wy = b0 * v0[1] + b1 * v1[1] + b2 * v2[1]
				wz = b0 * v0[2] + b1 * v1[2] + b2 * v2[2]

				z_val = depth_fn(wx, wy, wz)
				uv_coords_res = coord_fn(wx, wy, wz)
				iv_x = np.clip(np.round(x0 + uv_coords_res[0] * vw).astype(np.int32), 0, img_w - 1)
				iv_y = np.clip(np.round(y0 + uv_coords_res[1] * vh).astype(np.int32), 0, img_h - 1)

				z_closest = z_buf_filtered[iv_y, iv_x]
				occluded = z_val > z_closest + z_eps
				m_bool = tri_mask & (~occluded) & (patch_alpha > 127.5)
				if mat_grp in hair_material_ids:
					m_bool &= patch_sem == 1
				elif mat_grp >= 0:
					m_bool &= patch_sem != 1
					if use_back_hair_guard and patch_is_hair is not None:
						m_bool &= ~patch_is_hair

				if not np.any(m_bool):
					continue

				region = np.s_[py0:py1 + 1, px0:px1 + 1]
				xyz_pixels = np.stack((wx, wy, wz), axis=-1)
				atlas_xyz[region][m_bool] += xyz_pixels[m_bool] * w
				region_sem_weight = sem_wsum[region]
				sem_better = m_bool & (w > region_sem_weight)
				atlas_sem[region][sem_better] = patch_sem[sem_better]
				region_sem_weight[sem_better] = w
				region_mat_weight = atlas_mat_wsum[region]
				mat_better = m_bool & (w > region_mat_weight)
				atlas_mat_grp[region][mat_better] = mat_grp
				region_mat_weight[mat_better] = w

				atlas[py0:py1 + 1, px0:px1 + 1][m_bool] += patch[m_bool].astype(np.float32) * w
				wsum[py0:py1 + 1, px0:px1 + 1][m_bool] += w

		print(f"[3.4] Projecting {', '.join(available_views)} 2X views onto {len(tris)} triangles...", flush=True)
		proj_view("front", lambda *v: max(0.0, -v[1]) ** 1.25, lambda *v: ((v[0] - bx0) / bw, (bz1 - v[2]) / bh), lambda *v: v[1], block_hair_on_body=False)
		if "side" in available_views:
			mid_y = 0.5 * (by0 + by1)
			waist_z_3d = 0.5 * (bz0 + bz1)
			def side_coord_fn(x, y, z):
				cx_sil = 0.5
				uniform_scale = 1.0 / max(bw, bd, bh)
				px = cx_sil - (y - mid_y) * uniform_scale * bh
				if z >= waist_z_3d:
					py = 0.5 + (bz1 - z) / bh * 0.5
				else:
					py = 1.0 + (waist_z_3d - z) / bh * 0.5
				return (px, py)
			proj_view("side", lambda *v: abs(v[0]) ** 2, lambda *v: ((v[1] - by0) / bd, (bz1 - v[2]) / bh), lambda *v: (bx1 - v[0]) if v[0] >= 0.0 else (v[0] - bx0), block_hair_on_body=False)
		proj_view("back", lambda *v: max(0.0, v[1]) ** 1.25, lambda *v: ((bx1 - v[0]) / bw, (bz1 - v[2]) / bh), lambda *v: -v[1], block_hair_on_body=True)
		valid = wsum[:, :, 0] > 1e-4
		res_u8 = np.zeros((RES, RES, 3), dtype=np.uint8)
		res_u8[valid] = np.clip(atlas[valid] / wsum[valid], 0, 255).astype(np.uint8)
		atlas_xyz[valid] /= wsum[valid]
		raw_name = "stage3_02_" + "_".join(available_views) + "_raw.png"
		Image.fromarray(res_u8, "RGB").save(os.path.join(audit_dir, raw_name))

		print("[3.5] Closing 3D UV seams, applying AO bake & generating ID map...", flush=True)
		tris = data["tris"]
		def uv_texel(uv):
			return (int(round(float(uv[0]) * (RES - 1))), int(round((1.0 - float(uv[1])) * (RES - 1))))

		parent = list(range(len(tris)))
		def find(i):
			while parent[i] != i:
				parent[i] = parent[parent[i]]
				i = parent[i]
			return i
		def union(a, b):
			ra, rb = find(a), find(b)
			if ra != rb:
				parent[rb] = ra

		vertex_tri = {}
		for tri_index, tri in enumerate(tris):
			for uv in tri["us"]:
				key = uv_texel(uv)
				if key in vertex_tri:
					union(tri_index, vertex_tri[key])
				else:
					vertex_tri[key] = tri_index

		root_ids = {}
		triangle_islands = []
		triangle_centroids = []
		for tri_index in range(len(tris)):
			root = find(tri_index)
			if root not in root_ids:
				root_ids[root] = len(root_ids) + 1
			triangle_islands.append(root_ids[root])
			triangle_centroids.append(np.mean(np.asarray(tris[tri_index]["vs"], dtype=np.float32), axis=0))
		triangle_centroids = np.asarray(triangle_centroids, dtype=np.float32)
		island_mat_grp = {}
		for iid in range(1, len(root_ids) + 1):
			island_groups = np.asarray(tri_mat_group, dtype=np.int16)[np.asarray(triangle_islands) == iid]
			island_groups = island_groups[island_groups >= 0]
			if len(island_groups):
				counts = np.bincount(island_groups, minlength=4)
				island_mat_grp[iid] = int(np.argmax(counts))
			else:
				island_mat_grp[iid] = -1

		island_id = np.zeros((RES, RES), dtype=np.int32)
		for tri_index, tri in enumerate(tris):
			poly = np.asarray([uv_texel(uv) for uv in tri["us"]], dtype=np.int32)
			cv2.fillPoly(island_id, [poly], int(triangle_islands[tri_index]))
		for iid in range(1, len(root_ids) + 1):
			base = (island_id == iid).astype(np.uint8)
			expanded = cv2.dilate(base, np.ones((9, 9), dtype=np.uint8), iterations=1).astype(bool)
			island_id[expanded & (island_id == 0)] = iid
		surface_xyz = np.zeros((RES, RES, 3), dtype=np.float32)
		surface_valid = np.zeros((RES, RES), dtype=bool)
		for tri_index, tri in enumerate(tris):
			uvs = np.asarray([uv_texel(uv) for uv in tri["us"]], dtype=np.float32)
			v0, v1, v2 = np.asarray(tri["vs"], dtype=np.float32)
			min_x = max(0, int(np.floor(np.min(uvs[:, 0]))))
			max_x = min(RES - 1, int(np.ceil(np.max(uvs[:, 0]))))
			min_y = max(0, int(np.floor(np.min(uvs[:, 1]))))
			max_y = min(RES - 1, int(np.ceil(np.max(uvs[:, 1]))))
			if max_x < min_x or max_y < min_y:
				continue
			xs = np.arange(min_x, max_x + 1, dtype=np.float32)
			ys = np.arange(min_y, max_y + 1, dtype=np.float32)
			xx, yy = np.meshgrid(xs, ys)
			p0, p1, p2 = uvs
			denom = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
			if abs(denom) < 1e-6:
				continue
			b0 = ((p1[1] - p2[1]) * (xx - p2[0]) + (p2[0] - p1[0]) * (yy - p2[1])) / denom
			b1 = ((p2[1] - p0[1]) * (xx - p2[0]) + (p0[0] - p2[0]) * (yy - p2[1])) / denom
			b2 = 1.0 - b0 - b1
			mask = (b0 >= 0) & (b1 >= 0) & (b2 >= 0) & (island_id[min_y:max_y + 1, min_x:max_x + 1] == triangle_islands[tri_index])
			if np.any(mask):
				xyz = b0[:, :, None] * v0 + b1[:, :, None] * v1 + b2[:, :, None] * v2
				surface_xyz[min_y:max_y + 1, min_x:max_x + 1][mask] = xyz[mask]
				surface_valid[min_y:max_y + 1, min_x:max_x + 1][mask] = True

		empty_islands = []
		for iid in range(1, len(root_ids) + 1):
			island_mask = island_id == iid
			painted = valid & island_mask
			ys, xs = np.where(island_mask)
			if not ys.size:
				continue
			ry0, ry1 = int(ys.min()), int(ys.max()) + 1
			rx0, rx1 = int(xs.min()), int(xs.max()) + 1
			roi_region = island_mask[ry0:ry1, rx0:rx1]
			painted = valid[ry0:ry1, rx0:rx1] & roi_region
			if not np.any(painted):
				empty_islands.append(iid)
				continue
			roi_surface = surface_valid[ry0:ry1, rx0:rx1] & roi_region
			if not np.any(roi_surface):
				continue
			edt_res = distance_transform_edt(~roi_surface, return_indices=True)
			if not isinstance(edt_res, tuple) or len(edt_res) != 2:
				raise RuntimeError("distance_transform_edt did not return distances and indices")
			_, nearest_surface = edt_res
			roi_xyz = surface_xyz[ry0:ry1, rx0:rx1]
			roi_xyz[roi_region & ~roi_surface] = roi_xyz[nearest_surface[0][roi_region & ~roi_surface], nearest_surface[1][roi_region & ~roi_surface]]
			surface_xyz[ry0:ry1, rx0:rx1] = roi_xyz
			unpainted = roi_region & ~painted
			if np.any(unpainted):
				paint_xyz = surface_xyz[ry0:ry1, rx0:rx1][painted]
				paint_rgb = res_u8[ry0:ry1, rx0:rx1][painted].astype(np.float32)
				island_mat = island_mat_grp.get(iid, -1)
				same_mat = painted & (atlas_mat_grp[ry0:ry1, rx0:rx1] == island_mat)
				if island_mat >= 0 and np.any(same_mat):
					paint_xyz = surface_xyz[ry0:ry1, rx0:rx1][same_mat]
					paint_rgb = res_u8[ry0:ry1, rx0:rx1][same_mat].astype(np.float32)
				tree = KDTree(paint_xyz)
				target_xyz = roi_xyz[unpainted]
				k = min(6, len(paint_xyz))
				dists, indices = tree.query(target_xyz, k=k)
				dists = np.asarray(dists).reshape(len(target_xyz), k)
				indices = np.asarray(indices).reshape(len(target_xyz), k)
				weights = 1.0 / np.maximum(dists, 1e-5) ** 2
				colors = np.sum(paint_rgb[indices] * weights[:, :, None], axis=1) / np.sum(weights, axis=1)[:, None]
				roi_colors = res_u8[ry0:ry1, rx0:rx1]
				roi_colors[unpainted] = np.clip(colors, 0, 255).astype(np.uint8)
				roi_mat = atlas_mat_grp[ry0:ry1, rx0:rx1]
				if island_mat >= 0:
					roi_mat[unpainted] = island_mat

		Image.fromarray(res_u8, "RGB").save(os.path.join(audit_dir, "stage4_01_3d_seam_closed.png"))
		global_painted_xyz = atlas_xyz[valid]
		global_painted_rgb = res_u8[valid].astype(np.float32)
		for iid in empty_islands:
			island_triangles = np.asarray(triangle_islands) == iid
			island_center = np.mean(triangle_centroids[island_triangles], axis=0)
			island_mat = island_mat_grp.get(iid, -1)
			candidates = (atlas_mat_grp[valid] == island_mat) if island_mat >= 0 else np.ones(len(global_painted_xyz), dtype=bool)
			if not np.any(candidates):
				candidates = np.ones(len(global_painted_xyz), dtype=bool)
			if not len(global_painted_xyz):
				continue
			candidate_xyz = global_painted_xyz[candidates]
			candidate_rgb = global_painted_rgb[candidates]
			tree = KDTree(candidate_xyz)
			k = min(12, len(candidate_xyz))
			dists, indices = tree.query(island_center, k=k)
			dists = np.asarray(dists).reshape(-1)
			indices = np.asarray(indices).reshape(-1)
			weights = 1.0 / np.maximum(dists, 1e-5) ** 2
			fallback_color = np.sum(candidate_rgb[indices] * weights[:, None], axis=0) / np.sum(weights)
			res_u8[island_id == iid] = np.clip(fallback_color, 0, 255).astype(np.uint8)
			if island_mat >= 0:
				atlas_mat_grp[island_id == iid] = island_mat

		bilateral_result = res_u8.copy()
		for iid in range(1, len(root_ids) + 1):
			island_mask = island_id == iid
			ys, xs = np.where(island_mask)
			if not ys.size:
				continue
			ry0, ry1 = int(ys.min()), int(ys.max()) + 1
			rx0, rx1 = int(xs.min()), int(xs.max()) + 1
			roi_mask = island_mask[ry0:ry1, rx0:rx1]
			roi_rgb = res_u8[ry0:ry1, rx0:rx1].copy()
			roi_filtered = cv2.bilateralFilter(roi_rgb, d=5, sigmaColor=18, sigmaSpace=5)
			roi_out = bilateral_result[ry0:ry1, rx0:rx1]
			roi_out[roi_mask] = roi_filtered[roi_mask]
		res_u8 = bilateral_result
		if os.path.exists(ao_bake_path):
			ao_img = Image.open(ao_bake_path).convert("L")
			if ao_img.size != (RES, RES):
				ao_img = ao_img.resize((RES, RES), Image.Resampling.LANCZOS)
			ao_gray = np.asarray(ao_img, dtype=np.float32) / 255.0
			res_u8 = np.clip(
				res_u8.astype(np.float32) * (0.78 + 0.22 * ao_gray[:, :, None]),
				0,
				255,
			).astype(np.uint8)
		Image.fromarray(res_u8, "RGB").save(tex_png)
		Image.fromarray(res_u8, "RGB").save(os.path.join(audit_dir, "stage4_02_atlas_final.png"))
		idmap = np.zeros((RES, RES, 3), dtype=np.uint8)
		active_material_ids = np.unique(atlas_mat_grp[atlas_mat_grp >= 0])
		for color_index, mat_grp in enumerate(active_material_ids):
			hue = color_index / max(len(active_material_ids), 1)
			rgb = colorsys.hsv_to_rgb(hue, 0.85, 1.0)
			idmap[atlas_mat_grp == mat_grp] = np.asarray(
				[round(channel * 255) for channel in rgb],
				dtype=np.uint8,
			)
		idmap_png = os.path.splitext(tex_png)[0].replace("_albedo2k", "") + "_idmap2k.png"
		Image.fromarray(idmap, "RGB").save(idmap_png)

		print("[3.6] Exporting painted2x.obj & mesh_pack.zip...", flush=True)
		json.dump({"input_mesh": uv_obj, "tex_png": tex_png, "output_obj": out_obj, "apply_texture": True}, open(cfg_file, "w", encoding="utf-8"))
		r2 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", PAINT_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
		if r2.returncode != 0 or not os.path.exists(out_obj):
			raise RuntimeError(f"Falha ao exportar OBJ pintado:\n{r2.stderr}\n{r2.stdout}")

		if os.path.exists(out_mtl):
			mtl_txt = open(out_mtl, "r", encoding="utf-8", errors="replace").read()
			mtl_txt = mtl_txt.replace(tex_png, os.path.basename(tex_png)).replace(tex_png.replace("\\", "/"), os.path.basename(tex_png))
			open(out_mtl, "w", encoding="utf-8").write(mtl_txt)

		with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
			for fp in (out_obj, out_mtl, tex_png, idmap_png):
				if os.path.exists(fp):
					zf.write(fp, arcname=os.path.basename(fp))

		return out_obj, f"Pintura 2K De-Lit Unlit + Pacote ZIP ok ({len(data['tris'])} tris)"
	finally:
		for p in (uv_obj, uv_dump, cfg_file):
			if os.path.exists(p):
				try: os.remove(p)
				except Exception: pass

def paint_from_mv_batch(mesh_path, mv_images_batch):
	import math

	audit_dir = r"J:\TacticsPVP_Art\AI\ComfyUI\output\_audit_paint"
	os.makedirs(audit_dir, exist_ok=True)
	batch = mv_images_batch.detach().cpu().numpy() if hasattr(mv_images_batch, "detach") else np.asarray(mv_images_batch)
	if batch.ndim != 4 or batch.shape[0] != 6 or batch.shape[3] != 3:
		raise ValueError(f"Expected mv_images_batch with shape [6, H, W, 3], got {batch.shape}")
	if np.issubdtype(batch.dtype, np.floating) and batch.size and float(np.max(batch)) <= 1.5:
		batch = batch * 255.0
	batch = np.clip(batch, 0, 255).astype(np.uint8)
	views = []
	kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
	for i in range(6):
		rgb = batch[i]
		fg = (np.max(255 - rgb, axis=2) > 12).astype(np.uint8) * 255
		fg = cv2.erode(fg, kernel, iterations=1)
		Image.fromarray(rgb, "RGB").save(os.path.join(audit_dir, f"stage2_mv_view_{i}.png"))
		views.append((rgb, fg))

	stem = os.path.splitext(mesh_path)[0]
	tex_png = stem + "_albedo2k.png"
	out_obj = stem + "_painted2x.obj"
	out_mtl = stem + "_painted2x.mtl"
	out_zip = stem + "_mesh_pack.zip"
	work_dir = tempfile.mkdtemp(prefix="paint_mv_")
	uv_obj = os.path.join(work_dir, "uv_unwrapped.obj")
	uv_dump = os.path.join(work_dir, "uv_dump.json")
	uv_dump_npz = os.path.join(work_dir, "uv_dump.npz")
	cfg_file = os.path.join(work_dir, "paint_config.json")
	try:
		with open(cfg_file, "w", encoding="utf-8") as f:
			json.dump({"input_mesh": mesh_path, "uv_obj": uv_obj, "dump_json": uv_dump, "apply_texture": False}, f)
		r1 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", PAINT_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
		if r1.returncode != 0 or not os.path.exists(uv_dump):
			raise RuntimeError(f"Falha UV dump:\n{r1.stderr}\n{r1.stdout}")
		shutil.copy2(uv_obj, os.path.join(audit_dir, "stage3_uv_unwrapped.obj"))
		with open(uv_dump, "r", encoding="utf-8") as f:
			data = json.load(f)
		b = data["bounds"]
		bx0, bx1 = b["min_x"], b["max_x"]
		by0, by1 = b["min_y"], b["max_y"]
		bz0, bz1 = b["min_z"], b["max_z"]
		center = ((bx0 + bx1) / 2.0, (by0 + by1) / 2.0, (bz0 + bz1) / 2.0)
		ortho_scale = max(bz1 - bz0, bx1 - bx0, by1 - by0) * 1.15
		if ortho_scale <= 0:
			raise ValueError("Mesh bounds produce a non-positive orthographic scale")
		tris = data["tris"]
		np.savez_compressed(
			uv_dump_npz,
			bounds=np.asarray([bx0, bx1, by0, by1, bz0, bz1], dtype=np.float64),
			triangles_json=np.asarray(json.dumps(tris))
		)

		RES = 2048
		atlas = np.zeros((RES, RES, 3), dtype=np.float32)
		wsum = np.zeros((RES, RES), dtype=np.float32)
		height, width = views[0][0].shape[:2]
		azimuths = [0, 45, 90, 180, 270, 315]

		def uv_texel(uv):
			return (int(round(float(uv[0]) * (RES - 1))), int(round((1.0 - float(uv[1])) * (RES - 1))))

		for view_index, az in enumerate(azimuths):
			angle = math.radians(az)
			fwd = (-math.sin(angle), math.cos(angle), 0.0)
			right = (math.cos(angle), math.sin(angle), 0.0)
			rgb, fg = views[view_index]

			def camera_point(point):
				dx, dy, dz = point[0] - center[0], point[1] - center[1], point[2] - center[2]
				u = 0.5 + (dx * right[0] + dy * right[1]) / ortho_scale
				v = 0.5 - (dz / ortho_scale)
				depth = dx * fwd[0] + dy * fwd[1]
				return np.array([u * (width - 1), v * (height - 1)], dtype=np.float32), depth

			z_buf = np.full((height, width), np.inf, dtype=np.float32)
			for tri in tris:
				points = tri["vs"]
				projected = [camera_point(p) for p in points]
				p0, p1, p2 = (p[0] for p in projected)
				d0, d1, d2 = (p[1] for p in projected)
				min_x = max(0, int(np.floor(min(p0[0], p1[0], p2[0]))))
				max_x = min(width - 1, int(np.ceil(max(p0[0], p1[0], p2[0]))))
				min_y = max(0, int(np.floor(min(p0[1], p1[1], p2[1]))))
				max_y = min(height - 1, int(np.ceil(max(p0[1], p1[1], p2[1]))))
				if max_x < min_x or max_y < min_y:
					continue
				xs = np.arange(min_x, max_x + 1, dtype=np.float32)
				ys = np.arange(min_y, max_y + 1, dtype=np.float32)
				xx, yy = np.meshgrid(xs, ys)
				denom = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
				if abs(denom) < 1e-6:
					continue
				w0 = ((p1[1] - p2[1]) * (xx - p2[0]) + (p2[0] - p1[0]) * (yy - p2[1])) / denom
				w1 = ((p2[1] - p0[1]) * (xx - p2[0]) + (p0[0] - p2[0]) * (yy - p2[1])) / denom
				w2 = 1.0 - w0 - w1
				inside = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
				if np.any(inside):
					z = w0 * d0 + w1 * d1 + w2 * d2
					np.minimum.at(z_buf, (yy[inside].astype(np.int32), xx[inside].astype(np.int32)), z[inside])
			from scipy.ndimage import minimum_filter
			finite = np.isfinite(z_buf)
			if np.any(finite):
				filled = np.where(finite, z_buf, np.max(z_buf[finite]) + 1.0)
				z_buf = np.where(finite, minimum_filter(filled, size=3), np.inf)

			for tri in tris:
				nx, ny = tri["n"][:2]
				ndot = -(nx * fwd[0] + ny * fwd[1])
				if ndot <= 0.15:
					continue
				weight = ndot ** 2.2
				points = tri["vs"]
				projected = [camera_point(p) for p in points]
				src = np.asarray([p[0] for p in projected], dtype=np.float32)
				uvs = [uv_texel(uv) for uv in tri["us"]]
				dst = np.asarray(uvs, dtype=np.float32)
				px0 = max(0, int(np.floor(np.min(dst[:, 0]))) - 1)
				py0 = max(0, int(np.floor(np.min(dst[:, 1]))) - 1)
				px1 = min(RES - 1, int(np.ceil(np.max(dst[:, 0]))) + 1)
				py1 = min(RES - 1, int(np.ceil(np.max(dst[:, 1]))) + 1)
				if px1 <= px0 or py1 <= py0:
					continue
				M = cv2.getAffineTransform(src, dst - np.asarray([px0, py0], dtype=np.float32))
				patch_w, patch_h = px1 - px0 + 1, py1 - py0 + 1
				patch = cv2.warpAffine(rgb, M, (patch_w, patch_h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
				patch_fg = cv2.warpAffine(fg, M, (patch_w, patch_h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
				xs = np.arange(px0, px1 + 1, dtype=np.float32)
				ys = np.arange(py0, py1 + 1, dtype=np.float32)
				xx, yy = np.meshgrid(xs, ys)
				p0, p1, p2 = dst
				denom = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
				if abs(denom) < 1e-6:
					continue
				b0 = ((p1[1] - p2[1]) * (xx - p2[0]) + (p2[0] - p1[0]) * (yy - p2[1])) / denom
				b1 = ((p2[1] - p0[1]) * (xx - p2[0]) + (p0[0] - p2[0]) * (yy - p2[1])) / denom
				b2 = 1.0 - b0 - b1
				tri_mask = (b0 >= 0) & (b1 >= 0) & (b2 >= 0)
				if not np.any(tri_mask):
					continue
				wx = b0 * points[0][0] + b1 * points[1][0] + b2 * points[2][0]
				wy = b0 * points[0][1] + b1 * points[1][1] + b2 * points[2][1]
				wz = b0 * points[0][2] + b1 * points[1][2] + b2 * points[2][2]
				dx, dy, dz = wx - center[0], wy - center[1], wz - center[2]
				u = 0.5 + (dx * right[0] + dy * right[1]) / ortho_scale
				v = 0.5 - dz / ortho_scale
				ix = np.clip(np.round(u * (width - 1)).astype(np.int32), 0, width - 1)
				iy = np.clip(np.round(v * (height - 1)).astype(np.int32), 0, height - 1)
				depth = dx * fwd[0] + dy * fwd[1]
				z_closest = z_buf[iy, ix]
				visible = depth <= z_closest + 0.008
				mask = tri_mask & visible & (patch_fg > 127)
				if np.any(mask):
					atlas[py0:py1 + 1, px0:px1 + 1][mask] += patch[mask].astype(np.float32) * weight
					wsum[py0:py1 + 1, px0:px1 + 1][mask] += weight

		valid = wsum > 1e-4
		res_u8 = np.zeros((RES, RES, 3), dtype=np.uint8)
		res_u8[valid] = np.clip(atlas[valid] / wsum[valid, None], 0, 255).astype(np.uint8)
		Image.fromarray(res_u8, "RGB").save(os.path.join(audit_dir, "stage4_atlas_no_bleed.png"))

		parent = list(range(len(tris)))
		def find(i):
			while parent[i] != i:
				parent[i] = parent[parent[i]]
				i = parent[i]
			return i
		def union(a, b):
			ra, rb = find(a), find(b)
			if ra != rb:
				parent[rb] = ra

		vertex_tri = {}
		for tri_index, tri in enumerate(tris):
			for uv in tri["us"]:
				key = uv_texel(uv)
				if key in vertex_tri:
					union(tri_index, vertex_tri[key])
				else:
					vertex_tri[key] = tri_index
		root_ids = {}
		triangle_islands = []
		for tri_index in range(len(tris)):
			root = find(tri_index)
			if root not in root_ids:
				root_ids[root] = len(root_ids) + 1
			triangle_islands.append(root_ids[root])

		island_id = np.zeros((RES, RES), dtype=np.int32)
		for tri_index, tri in enumerate(tris):
			poly = np.asarray([uv_texel(uv) for uv in tri["us"]], dtype=np.int32)
			cv2.fillPoly(island_id, [poly], int(triangle_islands[tri_index]))
		for iid in range(1, len(root_ids) + 1):
			base = (island_id == iid).astype(np.uint8)
			expanded = cv2.dilate(base, np.ones((9, 9), dtype=np.uint8), iterations=1).astype(bool)
			island_id[expanded & (island_id == 0)] = iid
			painted = valid & (island_id == iid)
			if not np.any(painted):
				continue
			edt_result = distance_transform_edt(~painted, return_indices=True)
			if isinstance(edt_result, tuple) and len(edt_result) == 2:
				dist, indices = edt_result
				if isinstance(dist, np.ndarray) and isinstance(indices, np.ndarray):
					bleed = (island_id == iid) & ~valid & (dist <= 64.0)
					res_u8[bleed] = res_u8[indices[0][bleed], indices[1][bleed]]

		Image.fromarray(res_u8, "RGB").save(tex_png)
		Image.fromarray(res_u8, "RGB").save(os.path.join(audit_dir, "stage4_atlas_final.png"))
		with open(cfg_file, "w", encoding="utf-8") as f:
			json.dump({"input_mesh": uv_obj, "tex_png": tex_png, "output_obj": out_obj, "apply_texture": True}, f)
		r2 = subprocess.run([BLENDER_EXE, "-b", "--factory-startup", "--python-exit-code", "1", "-P", PAINT_SCRIPT, "--", cfg_file], capture_output=True, text=True, creationflags=0x08000000)
		if r2.returncode != 0 or not os.path.exists(out_obj):
			raise RuntimeError(f"Falha ao exportar OBJ pintado:\n{r2.stderr}\n{r2.stdout}")
		if os.path.exists(out_mtl):
			with open(out_mtl, "r", encoding="utf-8", errors="replace") as f:
				mtl_txt = f.read()
			mtl_txt = mtl_txt.replace(tex_png, os.path.basename(tex_png)).replace(tex_png.replace("\\", "/"), os.path.basename(tex_png))
			with open(out_mtl, "w", encoding="utf-8") as f:
				f.write(mtl_txt)
		with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
			for fp in (out_obj, out_mtl, tex_png):
				if os.path.exists(fp):
					zf.write(fp, arcname=os.path.basename(fp))
		return out_obj, "OK_MV_6VIEWS_ISLAND_DILATED"
	finally:
		shutil.rmtree(work_dir, ignore_errors=True)
