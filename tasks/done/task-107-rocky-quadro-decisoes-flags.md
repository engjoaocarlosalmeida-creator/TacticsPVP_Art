# task-107-rocky-quadro-decisoes-flags

## Objective
Quadro de decisoes do Joao com flags, nos dois Spaces: o da Muse chama desktop, o do Rocky chama workbench.

## Allowed Files
- C:\Users\joaoc\sala-tres\
- Spaces muse e rocky-custo-passivo, via acoes existentes.

## Forbidden Files
- server.py da Sala sem backup datado e sem mudar contrato das rotas existentes.

## Exact Requirements
1. Secao Decisoes suas no topo dos dois Spaces, mesma lista, numerada.
2. Tres flags por decisao: chat (vem para o chat principal), aprovado (Muse executa sem perguntar de novo), sem marca (fica esperando, sem perseguir).
3. Cada decisao em uma linha: o que e, o que trava se nao decidir.
4. Comecar com as decisoes abertas de hoje: governanca do lancador do ComfyUI, reliberar fila do Gemini, ordem numerica do despachante.

## Success Criteria
- Quadro visivel nos dois Spaces com as tres decisoes numeradas.
- Flag aprovado registrada e lida pela Muse.
- Mover para review ao terminar.

## Stop Criteria
- Se o Space nao aceitar a secao nova, parar e registrar o limite.

## RESULT (Rocky, 2026-12-13 03:57 America/Sao_Paulo)
- Fonte canonica criada: C:\Users\joaoc\sala-tres\decisoes_joao.json (versao 1, 3 decisoes numeradas, todas sem_marca; nenhuma flag marcada pelo agente).
- Workbench (Space rocky-custo-passivo): secao 'Decisoes suas' no topo com as 3 decisoes numeradas e as tres flags (chat / aprovado / sem marca) clicaveis; acoes registardecisoes, lerdecisoes e marcarflagdecisao publicadas. Build do Space concluido sem erro.
- Prova: lerdecisoes leu de volta as 3 decisoes na ordem (1 governanca-lancador-comfyui, 2 reliberar-fila-gemini, 3 ordem-numerica-despachante), todas flag=sem_marca, registado_em 2026-12-13T06:57:00Z.
- Desktop (Space da Muse): nao acessivel do ambiente do Rocky (artifact.list so mostra o workbench). A mesma lista vive na fonte canonica decisoes_joao.json; a Muse espelha no desktop e le flag 'aprovado' dai / via sincronizacao por carona do lerdecisoes. Nenhuma flag 'aprovado' existe ainda - so o Joao marca.
- server.py da sala nao foi tocado.
- Carona: sinal das vigias renovado (registado_em 2026-12-13T06:57:30Z); creditos_agentes.jsonl sem mudanca desde 2026-12-12 19:14, nada a registar.
- Movida para review para a Muse revisar e espelhar no desktop.
