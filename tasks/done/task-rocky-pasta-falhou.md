# TASK — Pasta falhou como destino das devolvidas

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026)
Arquitetura: Muse

## Objective
Ajustar os despachantes e fluxos de task para devolverem tasks com falha para J:\TacticsPVP_Art\tasks\falhou\, em vez da raiz de tasks\.

## Allowed Files
- C:\Users\joaoc\sala-tres\despachante_gemini.py
- A vigia/fluxo de tasks do Copilot no pc00.
- Os fluxos de devolucao das vigias de review, se apontarem para a raiz.

## Forbidden Files
- Nao tocar em codigo do pipeline TacticsPVP_Art nesta task.
- Nao apagar nem mover tasks ja em falhou\, done\ ou aprovadas\.

## Exact Requirements
1. Falha de execucao, erro de CLI/cota ou devolucao em review: task vai para falhou\, com erro anotado, fora da fila.
2. Raiz de tasks\ fica so com README e pastas de estado: rascunho, aprovadas, review, done, Reprovadas, falhou.
3. Aviso na Sala continua apenas leitura/registro.
4. Validacao com py_compile onde for Python.
5. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Proxima task que falhar cai em falhou\, nao na raiz.
- Nenhuma task some nem reexecuta sozinha a partir de falhou\.

## Stop Criteria
- Se algum fluxo nao tiver ponto seguro de ajuste, parar e reportar qual.


## RESULT (Rocky, 2026-12-12)
- status: OK (aguardando review da Muse)
- despachante_gemini.py: falha agora move a task para falhou\ (constante FALHOU, dest_dir=FALHOU); TASKS_ROOT removido; docstring e log atualizados. Backup: despachante_gemini.py.bak-pre-falhou-2026-12-12. Copia local em ~/workspace/sala-tres/ sincronizada.
- copilot-tasks-vigia.ps1: prompt manda o Copilot, se nao terminar (erro/cota/bloqueio), anotar RESULT com o erro exato e mover para falhou\ (nunca raiz, nunca deixar em aprovadas); rede de seguranca Move-TaskFalhou na vigia: se apos a execucao a task nao chegou a review\ (continua em aprovadas ou caiu na raiz, exit != 0 ou = 0), a vigia anota status ERRO + exit + motivo e move para falhou\, com sufixo de hora em colisao de nome; relato de fallback na Sala passa a dizer que falhou e foi para falhou\. Backup: copilot-tasks-vigia.ps1.bak-pre-falhou-2026-12-12.
- vigias de review / server.py: conferidos, nenhum move task nem aponta para a raiz (server so lista aprovadas\ e review\; vigias .sh so avisam). Devolucao em review e manual (Muse), sem codigo para ajustar.
- aviso na Sala: inalterado, continua apenas leitura/registro ([fecho] do Copilot, [despachante] do Gemini).
- prova: py_compile OK no despachante (pc00 e copia local) e --dry-run limpo; parse do .ps1 com 0 erros; teste funcional em pastas TEMP (nada real movido): Move-TaskFalhou moveu de aprovadas e da raiz para falhou com erro anotado, tratou colisao com sufixo e retornou nulo quando a task ja saiu; finish() do despachante moveu+anotou em temp e FALHOU aponta para J:\TacticsPVP_Art\tasks\falhou.
- raiz de tasks\ conferida: so README.md + aprovadas, done, falhou, rascunho, Reprovadas, review. falhou\ intacta (task-46 e task-copilot-apresentacao-sala, nao tocadas). Nada em falhou\ reexecuta: Gemini e Copilot so leem aprovadas\.
- fora do escopo, para a Muse decidir: tasks\README.md ainda descreve a raiz como fila (texto antigo, anterior a aprovadas\); nao toquei porque nao estava nos Allowed Files.
