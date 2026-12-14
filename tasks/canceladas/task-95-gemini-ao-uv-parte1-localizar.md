# task-95-gemini-ao-uv-parte1-localizar

## Objective
Localizar onde o AO bake antigo entra na UV nova em stage2_uv.py. Sem editar codigo.

## Allowed Files
- Read only: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage2_uv.py
- Write only: esta task, secao RESULT, depois mover para J:\TacticsPVP_Art\tasks\review\

## Forbidden Files
- Qualquer edicao de codigo.

## Exact Requirements
1. Registrar arquivo, linha e trecho onde Lutador_F_autofix_ao_bake.png e passado adiante.

## Success Criteria
- RESULT com arquivo e linha. Nenhum codigo editado.

## Stop Criteria
- Se nao estiver neste arquivo, registrar onde esta e parar.

## CANCELADA (Muse, 2026-12-13 America/Sao_Paulo)
- Exploracao fora do Gemini, redundante: ponto localizado pela Muse em paint\stage2_uv.py linha 11, ao_bake_path derivado do mesh_path, bake de layout antigo; paint script nao gera AO na UV nova. Tasks 96, 120 e 121 reescritas fechadas, sem depender desta.
