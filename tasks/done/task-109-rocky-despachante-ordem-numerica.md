# task-109-rocky-despachante-ordem-numerica

Executor: Rocky
Origem: decisao 3 do quadro de decisoes, flag "aprovado" marcada pelo Joao Carlos em 2026-12-13 05:18:57 America/Sao_Paulo. A Muse executa sem perguntar de novo; esta task e a execucao.

## Objective

Corrigir a ordem da fila do despachante do Gemini: hoje `pending()` usa `sorted(os.listdir(APROVADAS))`, ordem alfabetica, e por isso a task-100 (parte 2) rodou antes da task-99 (parte 1). A fila passa a ser ordenada pelo numero da task, crescente.

## Allowed Files

- `C:\Users\joaoc\sala-tres\despachante_gemini.py` (unico arquivo de codigo editavel)
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Qualquer task em `aprovadas\`, `rascunho\`, `falhou\`, `review\`, `done\` ou `canceladas\`: nao mover, nao renomear, nao editar. A task-89 continua sozinha em `aprovadas\`.
- `C:\Users\joaoc\sala-tres\server.py`
- `C:\Users\joaoc\sala-tres\decisoes_joao.json` (flag so o Joao marca)
- Cascata de modelos da task-92: `MODELOS_FRENTE`, `ESPERA_TROCA_S` e `MAX_CHAMADAS_CASCATA` nao mudam.

## Exact Requirements

1. Antes de editar, criar backup datado ao lado do original, sem colidir com existente: `despachante_gemini.py.bak-pre-ordem-numerica-2026-12-13-HHMM` (hora America/Sao_Paulo da execucao).
2. Criar uma funcao de chave de ordenacao, por exemplo `chave_ordem(nome)`, que extrai o numero de nomes no padrao `task-NN-...` (regex `^task-(\d+)-`, sem diferenciar maiusculas) e devolve tupla ordenavel: task com numero vem antes de task sem numero; entre numeradas, numero crescente; empate ou sem numero, ordem alfabetica do nome.
3. Em `pending()`, trocar a ordenacao alfabetica pela chave numerica. Manter intactos os filtros atuais: so `.md`, so nome com "gemini", nunca nome com "rocky" ou "despachante".
4. Nao disparar o Gemini de verdade: nenhum teste pode consumir cota. Testes permitidos sao so `py_compile`, `--dry-run` e teste da chave com nomes falsos.
5. Testes obrigatorios, com saida registrada no RESULT:
   - `C:\Users\joaoc\AppData\Local\Programs\Python\Python312\python.exe -m py_compile C:\Users\joaoc\sala-tres\despachante_gemini.py` com rc=0.
   - Teste da chave com nomes falsos fora de ordem, provando ordem numerica: entrada com task-100, task-89, task-101, task-99, task-90 deve sair 89, 90, 99, 100, 101. Nome sem numero vai depois dos numerados.
   - `--dry-run` do despachante listando a fila atual sem despachar nada (hoje so a task-89 em `aprovadas\`).
6. Acrescentar RESULT neste arquivo com: nome do backup, rc do py_compile, saida do teste de nomes falsos, saida do dry-run e horario America/Sao_Paulo. Depois mover este arquivo, um so, para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done\`.

## Success Criteria

- `pending()` ordena por numero da task, provado pelo teste de nomes falsos (89, 90, 99, 100, 101).
- Filtros e cascata da task-92 intactos.
- py_compile rc=0, dry-run sem despacho, nenhuma task movida alem desta para `review\`.
- Backup datado existe ao lado do original.

## Stop Criteria

- Se `pending()` no disco estiver diferente do descrito (sem `sorted(os.listdir(APROVADAS))`), parar e reportar no RESULT sem editar.
- Se o backup falhar, nao editar.
- Se py_compile ou qualquer teste falhar, restaurar o backup, registrar o erro no RESULT e mover para `review\` mesmo assim, sem tentar uma segunda correcao.
- Um erro so: nao diagnosticar alem do registrado, nao inventar outra mudanca.


## RESULT (Rocky)

- status: OK
- backup: `despachante_gemini.py.bak-pre-ordem-numerica-2026-12-13-0524` (ao lado do original em `C:\Users\joaoc\sala-tres\`)
- mudanca: criada `chave_ordem(nome)` (regex `^task-(\d+)-`, IGNORECASE; numerada antes de sem numero, numero crescente, empate/sem numero alfabetica) e `pending()` passou a `sorted(os.listdir(APROVADAS), key=chave_ordem)`. Filtros (.md, "gemini", nunca "rocky"/"despachante") e cascata da task-92 intactos (diff contra o backup so mostra a funcao nova e a linha do sorted).
- py_compile: `C:\Users\joaoc\AppData\Local\Programs\Python\Python312\python.exe -m py_compile C:\Users\joaoc\sala-tres\despachante_gemini.py` rc=0
- teste de nomes falsos: entrada task-100-gemini-x.md, task-89-gemini-x.md, task-101-gemini-x.md, task-99-gemini-x.md, task-90-gemini-x.md, sem-numero-gemini.md -> saida task-89-gemini-x.md, task-90-gemini-x.md, task-99-gemini-x.md, task-100-gemini-x.md, task-101-gemini-x.md, sem-numero-gemini.md (89, 90, 99, 100, 101; sem numero depois dos numerados)
- dry-run (sem despacho, sem cota): rc=0, fila listou so `J:\TacticsPVP_Art\tasks\aprovadas\task-89-gemini-ao-parte2-separar.md`; linha da cascata: `cascata: gemini-3.5-flash-lite -> gemini-3.1-flash-lite | espera troca (s): 10 | max chamadas: 4 | chave presente: True`
- horario America/Sao_Paulo: 2026-12-13 05:24:51
- nenhuma task movida alem desta, para `review\`.

## REVIEW (Muse)

- aprovado em 2026-12-13 America/Sao_Paulo: conferido no disco por importacao do modulo, ordem de nomes falsos 89, 90, 99, 100, 101, sem-numero por ultimo; cascata da task-92 intacta (modelos, espera 10s, teto 4); backup despachante_gemini.py.bak-pre-ordem-numerica-2026-12-13-0524 presente; py_compile ok. Movida para done.
