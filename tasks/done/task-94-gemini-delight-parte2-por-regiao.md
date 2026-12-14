# task-94-gemini-delight-parte2-por-regiao

## Objective
Etapa 1 do delight por regiao em paint\stage3_parsing.py: _delight_albedo aceita sem_map e calcula alvo por grupo semantico. Nao depende da task 93; o ponto ja esta localizado.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup ja feito pela Muse: stage3_parsing.py.bak-task94-2026-12-13-1728. Nao usar shell, nao rodar comandos, nao fazer backup.
2. Trocar somente o inicio de _delight_albedo pelo bloco abaixo: a funcao passa a aceitar sem_map opcional e, com ele, calcula o alvo de luma por grupo semantico 0-3, sem a calca preta puxar pele e tunica. Sem sem_map, comportamento identico ao atual. Indentacao com tabs igual a do arquivo.
   Antes (trecho exato, uma unica ocorrencia):
   ```python
def _delight_albedo(rgb, alpha):
	# De-lighting suave em espaco LAB: neutraliza sombras projetadas (ex.: queixo no pescoco) preservando cores e desgaste
	lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
	L = lab[:, :, 0]
	m = alpha.astype(np.float32)
	blur_L = cv2.GaussianBlur(L * m, (0, 0), 28.0) / np.maximum(cv2.GaussianBlur(m, (0, 0), 28.0), 1e-3)
	target_L = float(np.percentile(L[alpha], 62)) if np.any(alpha) else 140.0
	corr = np.clip(target_L - blur_L, -22.0, 38.0) * 0.55
   ```
   Depois (substituir por este bloco inteiro):
   ```python
def _delight_albedo(rgb, alpha, sem_map=None):
	# De-lighting suave em espaco LAB: neutraliza sombras projetadas (ex.: queixo no pescoco) preservando cores e desgaste
	lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
	L = lab[:, :, 0]
	m = alpha.astype(np.float32)
	blur_L = cv2.GaussianBlur(L * m, (0, 0), 28.0) / np.maximum(cv2.GaussianBlur(m, (0, 0), 28.0), 1e-3)
	global_target_L = float(np.percentile(L[alpha], 62)) if np.any(alpha) else 140.0
	target_L = np.full(L.shape, global_target_L, dtype=np.float32)
	if sem_map is not None:
		for sem_grp in (0, 1, 2, 3):
			grp_mask = alpha & (sem_map == sem_grp)
			if np.count_nonzero(grp_mask) >= 256:
				target_L[grp_mask] = float(np.percentile(L[grp_mask], 62))
	corr = np.clip(target_L - blur_L, -22.0, 38.0) * 0.55
   ```
3. Nao tocar em _load_2x_view, no SegFormer, em parse_views nem em nenhum outro trecho. Ligar o sem_map na chamada e a task-118.

## Success Criteria
- Somente o replace exato aplicado. Prova (py_compile, busca, diff) e da review da Muse no disco; nao usar shell.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, no workflow 3.

## Stop Criteria
- Se o trecho Antes nao existir neste arquivo, parar e registrar, sem editar outro arquivo.


## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Quebrada em duas etapas: esta muda so a funcao; a task-118 liga o sem_map na chamada.
- Task-93 cancelada por redundancia: exploracao fora do Gemini.
- Fila uma de cada vez, Rocky transporta sem mexer na estrutura; review no disco e da Muse. Nao rodar workflow nesta task.


## RESULT (despachante_gemini.py)
- status: OK
- modelo que executou: gemini-3.5-flash-lite (Gemini CLI, auto_edit)
- trocas de modelo: 0
- tentativas: gemini-3.5-flash-lite
- horario America/Sao_Paulo: 2026-12-13 17:33:07
- arquivo(s) alterado(s) verificado(s) no disco: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py
- mensagem na Sala: id 1100 (postada como Gemini)
