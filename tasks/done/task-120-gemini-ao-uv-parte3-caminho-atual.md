# task-120-gemini-ao-uv-parte3-caminho-atual

## Objective
Etapa 2 do AO na UV certa em paint\stage2_uv.py: ao_bake_path passa a apontar para stage2_ao_bake_current_uv.png no audit_dir, caminho do bake gerado na UV atual. Depende da task-96 em done.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage2_uv.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup ja feito pela Muse: stage2_uv.py.bak-task120-2026-12-13-1840. Nao usar shell, nao rodar comandos, nao fazer backup.
2. Pre-condicao: a task-96 ja esta em done e ao_bake_path esta vazio com o aviso. Se nao estiver, parar e registrar.
3. Trocar somente o bloco da task-96 pelo caminho do bake na UV atual, dentro do audit_dir. Indentacao com tabs igual a do arquivo.
   Antes (trecho exato apos a task-96, uma unica ocorrencia):
   ```python
	ao_bake_path = ""
	print("[3.2] AO bake antigo desativado: layout nao casa com a UV atual.", flush=True)
   ```
   Depois (substituir por esta linha inteira):
   ```python
	ao_bake_path = os.path.join(audit_dir, "stage2_ao_bake_current_uv.png")
   ```
4. Nao tocar no cfg, na chamada do Blender, no dump nem em nenhum outro trecho. Quem gera o arquivo e a task-121; ate la, o stage5 so usa o AO se o arquivo existir.

## Success Criteria
- Somente o replace exato aplicado. Prova (py_compile, busca, diff) e da review da Muse no disco; nao usar shell.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, no workflow 3.

## Stop Criteria
- Se o trecho Antes nao existir neste arquivo, ou a task-96 nao estiver em done, parar e registrar, sem editar outro arquivo.


## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Etapa nova da quebra da 96: caminho atual separado da geracao do bake, mesmo arquivo nunca em paralelo.
- Fila uma de cada vez, Rocky transporta sem mexer na estrutura; review no disco e da Muse. Nao rodar workflow nesta task.
- Ajustada sem shell apos o fecho aprovado da 96: backup feito pela Muse, prova na review.


## RESULT (despachante_gemini.py)
- status: OK
- modelo que executou: gemini-3.5-flash-lite (Gemini CLI, auto_edit)
- trocas de modelo: 0
- tentativas: gemini-3.5-flash-lite
- horario America/Sao_Paulo: 2026-12-13 18:45:09
- arquivo(s) alterado(s) verificado(s) no disco: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage2_uv.py
- mensagem na Sala: id 1140 (postada como Gemini)
