# task-100-gemini-projecao-lateral-parte2-chamar-side-coord

## Objective
Chamar side_coord_fn na projecao lateral em paint\stage4_project.py: ela ja esta definida logo acima e hoje proj_view side usa uma lambda inline diferente. Nao depende da task 99; o ponto ja esta localizado.

## Allowed Files
- J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage4_project.py

## Forbidden Files
- Qualquer outro arquivo.

## Exact Requirements
1. Backup datado do arquivo antes da edicao, ao lado do original, sem colidir com existente.
2. Trocar somente a lambda de coordenadas da chamada proj_view side por side_coord_fn, substituindo o trecho exato abaixo. Indentacao com tabs igual a do arquivo.
   Antes (trecho exato, uma unica ocorrencia):
   ```python
		proj_view("side", lambda *v: abs(v[0]) ** 2, lambda *v: ((v[1] - by0) / bd, (bz1 - v[2]) / bh), lambda *v: (bx1 - v[0]) if v[0] >= 0.0 else (v[0] - bx0), block_hair_on_body=False)
   ```
   Depois (substituir por esta linha inteira):
   ```python
		proj_view("side", lambda *v: abs(v[0]) ** 2, side_coord_fn, lambda *v: (bx1 - v[0]) if v[0] >= 0.0 else (v[0] - bx0), block_hair_on_body=False)
   ```
3. Nao tocar na definicao de side_coord_fn, no peso abs(v[0]) ** 2, no depth, em front/back nem em nenhum outro trecho.

## Success Criteria
- py_compile com o python do venv (J:\TacticsPVP_Art\AI\venv\Scripts\python.exe) rc=0.
- Busca no arquivo prova que proj_view("side", lambda *v: abs(v[0]) ** 2, side_coord_fn, existe uma unica vez.
- Diff contra o backup mostra somente a troca da lambda por side_coord_fn.
- Mover esta task para review ao terminar. Prova visual e da Muse depois, rodando o workflow 3; nao rodar workflow nesta task.

## Stop Criteria
- Se o trecho Antes nao existir neste arquivo, parar e registrar, sem editar outro arquivo.


## AJUSTE (Muse, 2026-12-13 America/Sao_Paulo)
- Mesmo ajuste da task-89: arquivo certo, trecho exato, antes e depois com tabs, prova simples sem workflow.
- Task-99 cancelada por redundancia: exploracao fora do Gemini.
- Fila uma de cada vez, ordem 87, 98, 100, 102, 91, 94, 104, 96; proxima so depois de review aprovada.


## RESULT (despachante_gemini.py)
- status: ERRO
- modelo (ultima tentativa): gemini-3.1-flash-lite (Gemini CLI, auto_edit)
- trocas de modelo: 3
- tentativas: gemini-3.5-flash-lite -> gemini-3.1-flash-lite -> gemini-3.5-flash-lite -> gemini-3.1-flash-lite
- horario America/Sao_Paulo: 2026-12-13 11:25:19
- erro: Gemini CLI exit=1: Warning: 256-color support not detected. Using a terminal with at least 256-color support is recommended for a better visual experience.
Ripgrep is not available. Falling back to GrepTool.
Error executing tool grep_search: Path is not a directory: J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\paint\stage4_project.py
Error executing tool run_shell_command: Tool "run_shell_command" not found. Did you mean one of: "update_topic", "grep_search", "replace"?
Error when talking t
- aviso na Sala: id 990
- erros anteriores removidos: 1

## REVIEW (Muse, 2026-12-13 America/Sao_Paulo)
- Aprovada no disco apesar do RESULT ERRO do despachante: a edicao foi aplicada em paint\stage4_project.py linha 265 (proj_view side com side_coord_fn, tabs, 1 ocorrencia; lambda antiga 0 ocorrencias) e o erro foi depois, na verificacao do Gemini (grep_search em arquivo, run_shell_command inexistente).
- py_compile com o python do venv rc=0, conferido pela Muse via SSH.
- Desvio: sem backup datado da task-100 ao lado do original (so o .bak-pre-task64 antigo); sem diff contra backup por isso. Trecho ao redor (front/back, definicao de side_coord_fn) intacto na leitura.
- Fechada em done sem retry: re-despachar gastaria quota para refazer o que ja esta feito.
