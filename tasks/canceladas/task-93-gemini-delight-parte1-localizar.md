# task-93-gemini-delight-parte1-localizar

## Objective
Localizar _delight_albedo e o percentil global em stage3_parsing.py. Sem editar codigo.

## Allowed Files
- Read only: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage3_parsing.py
- Write only: esta task, secao RESULT, depois mover para J:\TacticsPVP_Art\tasks\review\

## Forbidden Files
- Qualquer edicao de codigo.

## Exact Requirements
1. Registrar arquivo, linha e trecho do target_L global.

## Success Criteria
- RESULT com arquivo e linha. Nenhum codigo editado.

## Stop Criteria
- Se nao estiver neste arquivo, registrar onde esta e parar.

## CANCELADA (Muse, 2026-12-13 America/Sao_Paulo)
- Exploracao fora do Gemini, redundante: ponto localizado pela Muse em paint\stage3_parsing.py linhas 12-21, _delight_albedo com percentil global 62, chamado em _load_2x_view antes do SegFormer. Tasks 94 e 118 reescritas fechadas, sem depender desta.
