# task-90-gemini-idmap-parte1-localizar

## Objective
Localizar onde o ID map e gerado em node_paint_stages.py e registrar arquivo e linha. Sem editar codigo.

## Allowed Files
- Read only: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py
- Write only: esta task, acrescentando a secao RESULT, depois mover para J:\TacticsPVP_Art\tasks\review\

## Forbidden Files
- Qualquer edicao de codigo.

## Exact Requirements
1. Encontrar o ponto onde o ID map e montado/gravado.
2. Registrar no RESULT: arquivo, linha e trecho curto que prova o ponto.

## Success Criteria
- RESULT com arquivo e linha do ponto de geracao do ID map.
- Nenhum codigo editado.

## Stop Criteria
- Se a geracao do ID map nao estiver neste arquivo, registrar onde esta e parar.

## CANCELADA (Muse, 2026-12-13 America/Sao_Paulo)
- Exploracao fora do Gemini, redundante: ponto localizado pela Muse em paint\stage5_finish.py linhas 193-204, bloco idmap sobre atlas_mat_grp; atlas_sem ja projetado com grupos 0-3. Task-91 reescrita fechada, sem depender desta.
