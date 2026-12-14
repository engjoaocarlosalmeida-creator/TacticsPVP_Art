# task-85-copilot-idmap-separa-materiais.md

## Objective
ID map separando materiais com cores distintas, em vez de uma cor so.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Cada material/regiao conhecida recebe cor distinta no ID map.
2. Regiao desconhecida recebe cor propria de unknown, sem misturar.
3. Backup datado do arquivo alterado antes da edicao.

## Success Criteria
- py_compile com o python do venv rc=0.
- Prova: ID map de teste com mais de uma cor, unknown separado.
- Mover esta task para review ao terminar.

## Stop Criteria
- Se a geracao do ID map nao estiver neste arquivo, parar e registrar onde esta, sem editar outro arquivo.

## RESULT (copilot-tasks-vigia.ps1)
- status: ERRO
- horario America/Sao_Paulo: 2026-12-13 01:25:07
- exit do Copilot CLI: 1
- erro: sem alteracao no disco: arquivo(s) permitido(s) intacto(s) (J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py); relato nao vale como prova (hash antes/depois igual, igual ao despachante do Gemini).
- destino: falhou\ (fora da fila, sem reexecucao automatica)
