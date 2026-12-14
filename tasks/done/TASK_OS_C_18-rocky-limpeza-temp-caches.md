# TASK_OS_C_18-rocky-limpeza-temp-caches

## Objective
Limpar Temp do usuario + cache pip + npm-cache no pc00 (decisao do Joao 2026-12-14 14:56, ciclo 3 item 4: disco C: apertado, 16,1% livre).

## Allowed Files
- C:\Users\joaoc\AppData\Local\Temp\ (somente itens antigos, criterio abaixo)
- C:\Users\joaoc\AppData\Local\pip\cache\ (conteudo)
- C:\Users\joaoc\AppData\Local\npm-cache\ (conteudo)

## Forbidden Files
- .cache (2,9 GB), Downloads, programas instalados, perfis, pagefile, chaves, decisoes.

## Exact Requirements
1. Conferir idade/conteudo antes: Temp era 26,4 GB, quase tudo resto de extracao de Photos.zip de 07/12/2026.
2. Criterio registrado: no Temp, apagar somente item de topo modificado antes de 2026-12-13 00:00; recente fica; arquivo em uso que falhar e pulado e registrado.
3. pip/npm sao cache reconstruivel: apagar conteudo, pular falha.
4. Provar C: livre antes/depois e percentual.

## Success Criteria
C: acima de 20% livre; nada fora do escopo tocado.

## Stop Criteria
Conteudo inesperado no escopo ou falha em massa: parar e reportar.

## RESULT (Rocky, 2026-12-14)
- Antes: C: livre 74,33 GB (16,0%); Temp 26,406 GB; pip cache 4,655 GB; npm-cache 0,44 GB.
- Temp: 451 itens apagados (anteriores a 13/12, incluindo extracoes Photos.zip de 07/12), 163 recentes mantidos, 0 falhas/em uso; restou 0,257 GB.
- pip cache e npm-cache: conteudo apagado, 0 falhas, restante 0 GB.
- Depois: C: livre 105,61 GB (22,7%). Liberados ~31,3 GB. .cache, Downloads, programas e perfis nao tocados.
- Estado: review para a Muse.
