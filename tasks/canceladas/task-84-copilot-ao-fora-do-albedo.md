# task-84-copilot-ao-fora-do-albedo.md

## Objective
AO fora do albedo: albedo so com cor, AO em mapa separado.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Albedo final sem multiplicacao de AO.
2. AO gravado em arquivo proprio, como ja existe o ao_used.
3. Backup datado do arquivo alterado antes da edicao.

## Success Criteria
- py_compile com o python do venv rc=0.
- Prova: albedo de teste sem sombra queimada; arquivo de AO presente.
- Mover esta task para review ao terminar.

## Stop Criteria
- Se a mistura do AO nao estiver neste arquivo, parar e registrar onde esta, sem editar outro arquivo.

## RESULT (copilot-tasks-vigia.ps1)
- status: ERRO
- horario America/Sao_Paulo: 2026-12-13 01:24:52
- exit do Copilot CLI: 1
- erro: sem alteracao no disco: arquivo(s) permitido(s) intacto(s) (J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py); relato nao vale como prova (hash antes/depois igual, igual ao despachante do Gemini).
- destino: falhou\ (fora da fila, sem reexecucao automatica)
