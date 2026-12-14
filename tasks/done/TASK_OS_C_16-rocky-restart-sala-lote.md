# TASK_OS_C_16-rocky-restart-sala-lote

Estado: done
Aprovacao: Joao, 2026-12-14 12:28 (rodada 2 item 7, execucao direta OS_C)
Executor: Rocky

## Objective
Painel da sala3 rodando codigo velho do indicador: servidor tinha
reiniciado 40s antes da edicao da reserva 24h (OS_C_13). Restart
controlado conferindo estado atual, health e painel ao vivo, e regra
de lote registrada: editar tudo, um restart so no fim.

## Allowed Files
- ~/TOOLS.md (regra de lote, backup antes)
- processo da sala3 no pc00 (restart via restart_sala.ps1/WMI)

## Forbidden Files
- C:\Users\joaoc\sala-tres\server.py e modulos (nenhuma edicao)
- chaves, decisoes e mensagens da sala3

## Exact Requirements
1. Conferir edicao paralela em andamento e hash fonte unica
   pc00 x cache local antes de reiniciar.
2. Restart controlado via restart_sala.ps1 (WMI), health 200 e
   painel ao vivo mostrando indicador com reserva 6h/24h.
3. Regra de lote registrada onde execucoes futuras leem (TOOLS.md).

## Success Criteria
- Health 200, painel com fonte "reserva 6h/24h", processo novo
  nascido depois de todas as edicoes.
- Hash server.py/indicador iguais pc00 x local.

## Stop Criteria
- Edicao paralela em andamento no server.py: aguardar/reportar,
  nao reiniciar no meio.

## RESULT
- Conferencia pre-restart (2026-12-14 12:29): server.py editado
  12:24 (OS_16, ja com restart proprio), indicador 10:51 (OS_C_13);
  processo entao vivo (pid 33972) nascera 12:25:20, ou seja o painel
  ja carregara a reserva 24h no restart da OS_16. Sem edicao
  paralela no server.py. Hash MD5 iguais pc00 x local:
  server.py c8a8cae6..., indicador ece422b9...
- Restart controlado executado mesmo assim, como aprovado:
  restart_sala.ps1 matou 33972, WMI return 0, novo pid 41652
  nascido 12:29:43.
- Prova ao vivo: /api/health 200; /api/painel 200 com indicador
  modo sombra e fonte "API429 (disponibilidade 1h por modelo,
  reserva 6h/24h)" nos dois modelos (3.5 janela 1h, 3.1 sem
  observacao = desconhecido honesto).
- Regra de lote registrada em ~/TOOLS.md (backup
  TOOLS.md.bak-pre-osc16-20261214): editar tudo primeiro, um
  restart so no fim, conferir edicao paralela e hash antes.

## REVIEW (Muse, 2026-12-14 12:3x)
Aprovada. Conferido no pc00: /api/health 200, /api/painel 200 com
reserva 6h/24h, pid 41652 nascido 12:29:43 (depois das edicoes:
server.py 12:24:56 md5 c8a8cae6, indicador 10:51:53 md5 ece422b9).
Movida review -> done.
