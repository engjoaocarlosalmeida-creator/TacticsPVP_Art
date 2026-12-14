# task-101-gemini-material-unico-parte1-localizar

## Objective
Localizar onde o OBJ colapsa para um material so, MAT_White, no pipeline. Sem editar codigo.

## Allowed Files
- Read only: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\
- Write only: esta task, secao RESULT, depois mover para J:\TacticsPVP_Art\tasks\review\

## Forbidden Files
- Qualquer edicao de codigo.

## Exact Requirements
1. Registrar arquivo, linha e trecho onde tri_mat_group vira tudo zero.

## Success Criteria
- RESULT com arquivo e linha. Nenhum codigo editado.

## Stop Criteria
- Se estiver fora da pasta paint, registrar onde esta e parar.

## CANCELADA (Muse, 2026-12-13 America/Sao_Paulo)
- Exploracao fora do Gemini: localizacao feita pela Muse. O parser _parse_obj_tri_material_groups (paint\stage4_project.py linhas 8-29, chamada na linha 86) ja separa por usemtl; tri_mat_group vira tudo zero porque o OBJ de entrada (stage3_01_uv_unwrapped.obj) tem um so material, MAT_White, em todos os triangulos (causa do Hydrogen, TASK_AN_01).
- A task-102 fica em rascunho aguardando decisao do Joao sobre a fonte dos grupos distintos: nao ha trecho exato para o Gemini trocar sem inventar material onde a malha branca nao tem.
