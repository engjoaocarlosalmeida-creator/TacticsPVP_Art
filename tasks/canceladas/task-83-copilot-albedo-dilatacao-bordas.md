# task-83-copilot-albedo-dilatacao-bordas.md

## Objective
Dilatar as bordas das ilhas de UV no albedo final, para o preto do fundo nao vazar na textura a distancia.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Apos gerar o albedo, expandir a cor das ilhas para fora por alguns pixels sobre o fundo.
2. Nao alterar o interior das ilhas.
3. Backup datado do arquivo alterado antes da edicao.

## Success Criteria
- py_compile com o python do venv rc=0.
- Prova em imagem de teste: borda dilatada visivel, interior intacto.
- Mover esta task para review ao terminar.

## Stop Criteria
- Se a geracao do albedo nao estiver neste arquivo, parar e registrar onde esta, sem editar outro arquivo.

## RESULT (copilot-tasks-vigia.ps1)
- status: ERRO
- horario America/Sao_Paulo: 2026-12-13 01:24:37
- exit do Copilot CLI: 1
- erro: sem alteracao no disco: arquivo(s) permitido(s) intacto(s) (J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py); relato nao vale como prova (hash antes/depois igual, igual ao despachante do Gemini).
- destino: falhou\ (fora da fila, sem reexecucao automatica)
