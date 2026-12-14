# task-110-rocky-despachante-espera-crescente

Executor: Rocky
Origem: decisao do Joao Carlos no chat principal em 2026-12-13 05:30 America/Sao_Paulo: "Usa espera crescente: 10, 30 e 60 segundos". Contexto: a task-89 queimou as 4 chamadas da cascata em 2min25 com espera fixa de 10s e falhou por limite nos dois modelos.

## Objective

Trocar a espera fixa de 10s entre trocas de modelo da cascata do despachante do Gemini por espera crescente: troca 1 espera 10s, troca 2 espera 30s, troca 3 espera 60s. Nada mais muda.

## Allowed Files

- `C:\Users\joaoc\sala-tres\despachante_gemini.py` (unico arquivo de codigo editavel)
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Qualquer outra task em `aprovadas\`, `rascunho\`, `falhou\`, `review\`, `done\` ou `canceladas\`: nao mover, nao renomear, nao editar. Em especial, nao re-despachar a task-89.
- `C:\Users\joaoc\sala-tres\server.py`
- `C:\Users\joaoc\sala-tres\decisoes_joao.json`
- Modelos da cascata (`MODELOS_FRENTE`), teto `MAX_CHAMADAS_CASCATA = 4`, filtros de `pending()` e a ordem numerica da task-109 (`chave_ordem`): intactos.

## Exact Requirements

1. Antes de editar, criar backup datado ao lado do original, sem colidir com existente: `despachante_gemini.py.bak-pre-espera-crescente-2026-12-13-HHMM` (hora America/Sao_Paulo da execucao).
2. Substituir `ESPERA_TROCA_S = 10` por `ESPERAS_TROCA_S = (10, 30, 60)`.
3. Criar funcao `espera_da_troca(n)` que devolve a espera da troca numero n (1-based): 1 -> 10, 2 -> 30, 3 -> 60, e qualquer n maior devolve o ultimo valor, 60.
4. Em `run_cascata`, a espera antes de chamar o outro modelo passa a ser `espera_da_troca(trocas)` (com `trocas` ja incrementado), e a linha de log "limite/503 em ...; espera %ss e troca para ..." mostra a espera real daquela troca.
5. Atualizar os textos que citam a espera fixa: docstring do modulo e a linha do `--dry-run`, que passa a mostrar a sequencia (por exemplo `esperas troca (s): 10 -> 30 -> 60`). Nenhuma referencia restante a `ESPERA_TROCA_S` no arquivo.
6. Nao disparar o Gemini de verdade: nenhum teste pode consumir cota. Testes permitidos sao so `py_compile`, importacao do modulo com teste de `espera_da_troca` e `--dry-run`.
7. Testes obrigatorios, com saida registrada no RESULT:
   - `C:\Users\joaoc\AppData\Local\Programs\Python\Python312\python.exe -m py_compile C:\Users\joaoc\sala-tres\despachante_gemini.py` com rc=0.
   - Teste importando o modulo: `espera_da_troca(1)`, `(2)`, `(3)`, `(4)` devem sair 10, 30, 60, 60; `MODELOS_FRENTE` e `MAX_CHAMADAS_CASCATA` conferidos intactos.
   - `--dry-run` com rc=0, sem despacho, mostrando a sequencia de esperas.
8. Acrescentar RESULT neste arquivo com: nome do backup, rc do py_compile, saida do teste de `espera_da_troca`, saida do dry-run e horario America/Sao_Paulo. Depois mover este arquivo, um so, para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done\`.

## Success Criteria

- Esperas da cascata sao 10s, 30s e 60s nas trocas 1, 2 e 3, provado pelo teste de `espera_da_troca`.
- Log de troca mostra a espera real; dry-run mostra a sequencia.
- Modelos, teto de 4 chamadas, filtros e ordem numerica intactos.
- py_compile rc=0, nenhum despacho real, nenhuma task movida alem desta para `review\`.
- Backup datado existe ao lado do original.

## Stop Criteria

- Se o arquivo no disco nao tiver `ESPERA_TROCA_S = 10` nem o `time.sleep(ESPERA_TROCA_S)` em `run_cascata`, parar e reportar no RESULT sem editar.
- Se o backup falhar, nao editar.
- Se py_compile ou qualquer teste falhar, restaurar o backup, registrar o erro no RESULT e mover para `review\` mesmo assim, sem tentar uma segunda correcao.
- Um erro so: nao diagnosticar alem do registrado, nao inventar outra mudanca.


## RESULT

Executor: Rocky, 2026-12-13 05:32 America/Sao_Paulo.

- Backup: `despachante_gemini.py.bak-pre-espera-crescente-2026-12-13-0532` ao lado do original em `C:\Users\joaoc\sala-tres\`.
- Mudanca: `ESPERA_TROCA_S = 10` virou `ESPERAS_TROCA_S = (10, 30, 60)`; nova `espera_da_troca(n)` (1-based, acima do fim devolve 60); em `run_cascata`, log e `time.sleep` usam `espera_da_troca(trocas)` com `trocas` ja incrementado, log mostra a espera real; docstring do modulo, docstring de `run_cascata` e linha do `--dry-run` atualizados; nenhuma referencia restante a `ESPERA_TROCA_S` (conferido: 0). Modelos, teto de 4, filtros e ordem numerica intactos (diff contra o backup so mostra as linhas da espera).
- py_compile: rc=0.
- Teste de importacao: `espera_da_troca: [10, 30, 60, 60]`; `ESPERAS_TROCA_S: (10, 30, 60)`; `MODELOS_FRENTE: ('gemini-3.5-flash-lite', 'gemini-3.1-flash-lite')`; `MAX_CHAMADAS_CASCATA: 4`; teste ok.
- `--dry-run` rc=0, sem despacho (nenhuma task pendente listada): `cascata: gemini-3.5-flash-lite -> gemini-3.1-flash-lite | esperas troca (s): 10 -> 30 -> 60 | max chamadas: 4 | chave presente: True`.
- Nenhum despacho real do Gemini; nenhuma outra task movida.
