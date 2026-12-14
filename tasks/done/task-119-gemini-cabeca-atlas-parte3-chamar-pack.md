# task-119-gemini-cabeca-atlas-parte3-chamar-pack

## Objective
Etapa 2 da cabeca no atlas em blender_scripts\paint_2x_views_V01.py: chamar _scale_head_uv_islands depois do smart_project e empacotar com pack_islands. Depende da task-104 em done.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\paint_2x_views_V01.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup ja feito pela Muse: paint_2x_views_V01.py.bak-task119-2026-12-13-1816. Nao usar shell, nao rodar comandos, nao fazer backup.
2. Pre-condicao: a task-104 ja esta em done e _scale_head_uv_islands existe no arquivo. Se nao existir, parar e registrar.
3. Trocar somente a linha do smart_project pelo bloco abaixo: projeta sem scale_to_bounds, escala as ilhas da cabeca 3,0x e empacota tudo com pack_islands preservando os tamanhos relativos. Indentacao com espacos igual a do arquivo.
   Antes (trecho exato, uma unica ocorrencia):
   ```python
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.008, area_weight=0.0, correct_aspect=True, scale_to_bounds=True)
   ```
   Depois (substituir por este bloco inteiro):
   ```python
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.008, area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
    _scale_head_uv_islands(obj, factor=3.0)
    bpy.ops.uv.pack_islands(margin=0.008, rotate=False, scale=True)
   ```
4. Nao tocar no helper, no dump de triangulos, no export nem em nenhum outro trecho.

## Success Criteria
- Somente os replaces exatos aplicados. Prova (py_compile, busca, diff) e da review da Muse no disco; nao usar shell.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, no workflow 3.

## Stop Criteria
- Se o trecho Antes nao existir neste arquivo, ou a task-104 nao estiver em done, parar e registrar, sem editar outro arquivo.


## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Etapa nova da quebra da 104: helper primeiro, chamada e pack depois, mesmo arquivo nunca em paralelo.
- Fila uma de cada vez, Rocky transporta sem mexer na estrutura; review no disco e da Muse. Nao rodar workflow nesta task.


## RESULT (despachante_gemini.py)
- status: ERRO
- modelo (ultima tentativa): gemini-3.1-flash-lite (Gemini CLI, auto_edit)
- trocas de modelo: 3
- tentativas: gemini-3.5-flash-lite -> gemini-3.1-flash-lite -> gemini-3.5-flash-lite -> gemini-3.1-flash-lite
- horario America/Sao_Paulo: 2026-12-13 18:22:14
- erro: Gemini CLI exit=1: Warning: 256-color support not detected. Using a terminal with at least 256-color support is recommended for a better visual experience.
Ripgrep is not available. Falling back to GrepTool.
Error executing tool run_shell_command: Tool "run_shell_command" not found. Did you mean one of: "update_topic", "grep_search", "replace"?
Error executing tool grep_search: Path is not a directory: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\paint_2x_views_V01.py
Attemp
- aviso na Sala: id 1131
- erros anteriores removidos: 0

## REVIEW (Muse, 2026-12-13 America/Sao_Paulo)
- Fecho aprovado apesar do RESULT de erro: a edicao entrou exata (diff contra o backup so com a troca pedida, linhas 77-79), compile ok, sem lock. A falha foi na verificacao do Gemini (run_shell_command inexistente e grep_search em arquivo), nao na edicao. Sem nova tentativa: o trecho Antes ja nao existe.
