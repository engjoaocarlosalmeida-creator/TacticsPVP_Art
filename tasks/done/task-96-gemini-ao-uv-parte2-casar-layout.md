# task-96-gemini-ao-uv-parte2-casar-layout

## Objective
Etapa 1 do AO na UV certa em paint\stage2_uv.py: desativar o ao_bake_path derivado do mesh_path, bake de layout antigo sobre UV nova. Nao depende da task 95; o ponto ja esta localizado. Depende da task-119 em done.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage2_uv.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup ja feito pela Muse: stage2_uv.py.bak-task96-2026-12-13-1826. Nao usar shell, nao rodar comandos, nao fazer backup.
2. Pre-condicao: a task-119 ja esta em done. Se nao estiver, parar e registrar.
3. Desativar somente o AO bake de layout antigo, substituindo o trecho exato abaixo. Com ao_bake_path vazio, o stage5 nao salva ao_used de layout desencontrado. Indentacao com tabs igual a do arquivo.
   Antes (trecho exato, uma unica ocorrencia):
   ```python
	ao_bake_path = os.path.splitext(mesh_path)[0] + "_ao_bake.png"
   ```
   Depois (substituir por este bloco inteiro):
   ```python
	ao_bake_path = ""
	print("[3.2] AO bake antigo desativado: layout nao casa com a UV atual.", flush=True)
   ```
4. Nao tocar no cfg, na chamada do Blender, no dump nem em nenhum outro trecho. Gerar o bake na UV atual e as tasks 120 e 121, depois do layout final da cabeca.

## Success Criteria
- Somente o replace exato aplicado. Prova (py_compile, busca, diff) e da review da Muse no disco; nao usar shell.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, no workflow 3.

## Stop Criteria
- Se o trecho Antes nao existir neste arquivo, ou a task-119 nao estiver em done, parar e registrar, sem editar outro arquivo.


## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Quebrada em etapas: esta desativa o bake antigo; 120 aponta o caminho atual e 121 gera o bake.
- Task-95 cancelada por redundancia: exploracao fora do Gemini.
- Fila uma de cada vez, Rocky transporta sem mexer na estrutura; review no disco e da Muse. Nao rodar workflow nesta task.
- Ajustada sem shell apos o fecho aprovado da 119: backup feito pela Muse, prova na review.


## RESULT (despachante_gemini.py)
- status: ERRO
- modelo (ultima tentativa): nenhum (Gemini CLI, auto_edit)
- trocas de modelo: 0
- tentativas: nenhuma
- horario America/Sao_Paulo: 2026-12-13 18:29:26
- erro: Gemini CLI exit=1: Warning: 256-color support not detected. Using a terminal with at least 256-color support is recommended for a better visual experience.
Ripgrep is not available. Falling back to GrepTool.
Error executing tool grep_search: Path is not a directory: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage2_uv.py
Error executing tool run_shell_command: Tool "run_shell_command" not found. Did you mean one of: "update_topic", "grep_search", "replace"?
Error when talking to Gem
- aviso na Sala: id 1136
- erros anteriores removidos: 0

## REVIEW (Muse, 2026-12-13 America/Sao_Paulo)
- Fecho aprovado com correcao direta da Muse apos a falha do Gemini (grep_search em arquivo e run_shell_command inexistente, edicao nao entrou): replace exato aplicado em paint/stage2_uv.py, diff contra stage2_uv.py.bak-task96-2026-12-13-1826 so com a troca pedida, py_compile ok. Sem nova tentativa do Gemini no mesmo erro de ferramenta.
