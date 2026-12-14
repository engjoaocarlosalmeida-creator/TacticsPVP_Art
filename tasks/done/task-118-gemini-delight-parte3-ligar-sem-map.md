# task-118-gemini-delight-parte3-ligar-sem-map

## Objective
Etapa 2 do delight por regiao em paint\stage3_parsing.py: parse_views recarrega cada vista com o sem_map do SegFormer, para o alvo de luma ser por regiao. Depende da task-94 em done.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup ja feito pela Muse: stage3_parsing.py.bak-task118-2026-12-13-1735. Nao usar shell, nao rodar comandos, nao fazer backup.
2. Pre-condicao: a task-94 ja esta em done e _delight_albedo ja aceita sem_map. Se nao aceitar, parar e registrar.
3. Trocar os tres trechos exatos abaixo, nesta ordem, sem tocar em mais nada. Indentacao com tabs igual a do arquivo.
   Antes 1:
   ```python
def _load_2x_view(path):
	im = Image.open(path).convert("RGBA")
	arr = np.array(im, dtype=np.uint8)
	alpha_channel = arr[:, :, 3]
	alpha = alpha_channel > 128
	rgb_clean = _delight_albedo(arr[:, :, :3], alpha)
   ```
   Depois 1:
   ```python
def _load_2x_view(path, sem_map=None):
	im = Image.open(path).convert("RGBA")
	arr = np.array(im, dtype=np.uint8)
	alpha_channel = arr[:, :, 3]
	alpha = alpha_channel > 128
	rgb_clean = _delight_albedo(arr[:, :, :3], alpha, sem_map=sem_map)
   ```
   Antes 2:
   ```python
	views = {}
	for k in available_views:
		vp = os.path.join(views_2x_dir, f"input_{k}_2x.png")
		if not os.path.exists(vp):
			vp = os.path.join(views_2x_dir, f"input_{k}_nobg.png")
		views.__setitem__(k, _load_2x_view(vp))
   ```
   Depois 2:
   ```python
	views = {}
	view_paths = {}
	for k in available_views:
		vp = os.path.join(views_2x_dir, f"input_{k}_2x.png")
		if not os.path.exists(vp):
			vp = os.path.join(views_2x_dir, f"input_{k}_nobg.png")
		view_paths[k] = vp
		views.__setitem__(k, _load_2x_view(vp))
   ```
   Antes 3:
   ```python
		sem_maps[k] = _map_segformer_to_material_groups(raw_sem_map)
   ```
   Depois 3:
   ```python
		sem_maps[k] = _map_segformer_to_material_groups(raw_sem_map)
		views[k] = _load_2x_view(view_paths[k], sem_map=sem_maps[k])
   ```
4. O SegFormer continua rodando sobre a vista com delight global; a vista final de cada k e recarregada do arquivo com delight por regiao. Nao tocar no SegFormer, no mapeamento de grupos nem no NPZ.

## Success Criteria
- Somente os tres replaces exatos aplicados. Prova (py_compile, busca, diff) e da review da Muse no disco; nao usar shell.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, no workflow 3.

## Stop Criteria
- Se qualquer trecho Antes nao existir neste arquivo, ou a task-94 nao estiver em done, parar e registrar, sem editar outro arquivo.


## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Etapa nova da quebra da 94: funcao primeiro, ligacao depois, mesmo arquivo nunca em paralelo.
- Fila uma de cada vez, Rocky transporta sem mexer na estrutura; review no disco e da Muse. Nao rodar workflow nesta task.
