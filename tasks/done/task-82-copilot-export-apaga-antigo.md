# task-82-copilot-export-apaga-antigo.md

## Objective
Exportacao apaga o arquivo antigo antes de gravar o novo e acusa alto se a gravacao falhar. Nunca deixar arquivo velho disfarcado de novo.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_inspect_export_3d.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Antes de gravar o GLB de saida, apagar ou renomear o arquivo antigo de mesmo nome.
2. Se a gravacao falhar (arquivo em uso ou outro erro), registrar erro claro no log e no retorno, sem deixar o antigo no lugar.
3. Backup datado do arquivo alterado antes da edicao.

## Success Criteria
- py_compile com o python do venv rc=0.
- Prova simulada: destino ocupado nao deixa arquivo antigo como se fosse novo; erro registrado.
- Mover esta task para review ao terminar.

## Stop Criteria
- Se o ponto de gravacao nao estiver neste arquivo, parar e registrar onde esta, sem editar outro arquivo.

## RESULT
- Exportacao final agora remove os GLBs antigos antes da gravacao, registra erros de arquivo ocupado/copia/Blender no log e retorno e remove arquivo parcial apos falha.
- Sala3 message id: 910

## RESULT (copilot-tasks-vigia.ps1 - prova no disco)
- status: OK (edicao provada no disco)
- horario America/Sao_Paulo: 2026-12-13 01:24:19
- arquivo(s) permitido(s) alterado(s) (hash mudou): J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_inspect_export_3d.py
