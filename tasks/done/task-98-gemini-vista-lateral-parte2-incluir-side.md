# task-98-gemini-vista-lateral-parte2-incluir-side

## Objective
Incluir a vista lateral da folha de 3 colunas em paint\stage1_views.py: recortar a coluna do meio como side, para gerar input_side_2x.png. Nao depende da task 97; o ponto ja esta localizado e prepare_2x_views ja aceita side quando o arquivo existe.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage1_views.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup datado do arquivo antes da edicao, ao lado do original, sem colidir com existente.
2. Acrescentar somente a entrada side em views_dict, substituindo o trecho exato abaixo. Indentacao com tabs igual a do arquivo.
   Antes (trecho exato, uma unica ocorrencia):
   ```python
		views_dict = {
			"front": im.crop((0, 0, col_w, h)),
			"back": im.crop((2 * col_w, 0, w, h))
		}
   ```
   Depois (substituir por este bloco inteiro):
   ```python
		views_dict = {
			"front": im.crop((0, 0, col_w, h)),
			"side": im.crop((col_w, 0, 2 * col_w, h)),
			"back": im.crop((2 * col_w, 0, w, h))
		}
   ```
3. Nao tocar em prepare_2x_views, no upscale, no rembg nem em nenhum outro trecho.

## Success Criteria
- py_compile com o python do venv (J:\TacticsPVP_Art\AI\venv\Scripts\python.exe) rc=0.
- Busca no arquivo prova que "side": im.crop((col_w, 0, 2 * col_w, h)) existe uma unica vez.
- Diff contra o backup mostra somente a linha side acrescentada.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, rodando o workflow 3; nao rodar workflow nesta task.

## Stop Criteria
- Se o trecho Antes nao existir neste arquivo, parar e registrar, sem editar outro arquivo.





## AJUSTE (Muse, 2026-12-13 America/Sao_Paulo)
- Mesmo ajuste da task-89: arquivo certo, trecho exato, antes e depois com tabs, prova simples sem workflow.
- Task-97 cancelada por redundancia: exploracao fora do Gemini.
- Fila uma de cada vez, ordem 87, 98, 100, 102, 91, 94, 104, 96; proxima so depois de review aprovada.


## RESULT (despachante_gemini.py)
- status: OK
- modelo que executou: gemini-3.1-flash-lite (Gemini CLI, auto_edit)
- trocas de modelo: 3
- tentativas: gemini-3.5-flash-lite -> gemini-3.1-flash-lite -> gemini-3.5-flash-lite -> gemini-3.1-flash-lite
- horario America/Sao_Paulo: 2026-12-13 11:17:14
- arquivo(s) alterado(s) verificado(s) no disco: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage1_views.py
- mensagem na Sala: id 988 (postada como Gemini)
