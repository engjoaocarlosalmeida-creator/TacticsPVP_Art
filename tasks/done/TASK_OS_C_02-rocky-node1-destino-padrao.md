# TASK_OS_C_02 — Node-1: destino padrao derivado do concept sheet

Executor: Rocky
Solicitante: Joao Carlos (13/12/2026)
Arquitetura: Muse
Estado: RASCUNHO — nao executar sem chamada do Joao.

## Objective
No node-1 "Vistas 2X" (TacticsPaintStage1Views), derivar `views_2x_dir`
automaticamente da pasta do `concept_sheet_path` escolhido, em vez de exigir
escolha manual do destino. Motivo: destino escolhido na mao ja causou erro de
validacao em 13/12/2026 00:37 (workflow salvo com valor antigo, so a pasta,
saida ignorada). Um campo a menos para errar: escolhe-se a referencia, o
destino se preenche sozinho.

## Allowed Files
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (editar so este arquivo)

## Forbidden Files
- Nao editar workflow JSON, outros nodes, JS ou scripts do Blender.
- Nao mudar o formato das saidas (`views_2x_dir`, `available_views`) nem os nomes dos arquivos gerados.
- Nao remover a possibilidade de destino diferente se o desenho atual permitir sem complicar; se nao permitir, registrar no RESULT e seguir com o padrao derivado.

## Exact Requirements
1. Backup datado do arquivo antes de editar.
2. Quando `views_2x_dir` nao for informado ou estiver vazio, derivar da pasta do `concept_sheet_path` escolhido.
3. Workflow antigo com valor manual valido continua funcionando (compatibilidade).
4. Log claro do destino usado (derivado ou manual).
5. Validacao com `py_compile` no Python do venv, rc=0. Nao esperar diagnostico de IDE.
6. Prova: teste simulado dos dois casos (vazio deriva; manual valido respeitado), sem rodar o pipeline inteiro.
7. Ao terminar, mover esta task para `review\`, nunca direto para `done\`.

## Success Criteria
- Escolher so o concept sheet basta para rodar o node-1, destino derivado correto.
- Valor manual valido continua respeitado.
- `py_compile` rc=0 e prova registrada no RESULT.

## Stop Criteria
- Se derivar o destino exigir mudar a interface do node (entradas/saidas) de forma incompativel com workflows salvos, parar e reportar a diferenca exata, sem inventar migracao.

## RESULT (Rocky, 2026-12-13 22:48 -03, aprovada pelo Joao)
Estado: executada, em review para a Muse. ComfyUI ja aberto so pega o codigo novo no proximo arranque.

O que mudou (so em node_paint_stages.py):
- Backup datado antes de editar: node_paint_stages.py.bak-pre-osc02-20261213-224931 (md5 original 85ea990cf306bf2ba50880ac7a93a9e4 conferido antes de publicar; md5 novo deb6daf6a4d666da408b2205ab040af4 igual pc00/local).
- Dropdown views_2x_dir ganhou opcao vazia com default vazio: node novo nasce derivando; workflow antigo com valor manual continua na lista e e respeitado. Interface compativel (mesmo widget, valores superset).
- Helper _resolve_stage1_views_dir: manual valido (pasta existente) respeitado; vazio ou invalido com concept sheet escolhido deriva da pasta do concept sheet; sem concept e sem manual valido, erro aparece como antes.
- Log claro: [TacticsPaintStage1Views] views_2x_dir derivado|manual: <destino>.
- Vistas geradas (input_*_2x.png) sao copiadas do audit para o destino efetivo e o node retorna esse destino em views_2x_dir; formato das saidas e nomes dos arquivos intactos.

Provas:
- py_compile no Python do venv, rc=0.
- Teste simulado no pc00 extraindo o helper do arquivo real, sem rodar pipeline/ComfyUI: 5/5 PASS (vazio deriva; manual valido respeitado; manual invalido deriva; sem concept manual valido; sem nada vazio) + dropdown com opcao vazia/default vazio. ALL PASS.
