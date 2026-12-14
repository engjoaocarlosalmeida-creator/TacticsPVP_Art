# task-116-rocky-despachante-ultimo-erro

Executor: Rocky
Origem: decisao do Joao Carlos no chat principal em 2026-12-13 06:42 America/Sao_Paulo: regra de manter so o ultimo erro, so para o Gemini. Contexto: a task-89 acumulou tres RESULT de erro por quota e foi limpa a mao, deixando so o ultimo; arquivo menor gasta menos contexto na proxima tentativa.

## Objective

No despachante do Gemini, ao anotar um novo RESULT de erro numa task, remover os RESULT de erro anteriores do proprio despachante, deixando so o ultimo. Regra so do Gemini: Copilot e Rocky nao mudam.

## Allowed Files

- `C:\Users\joaoc\sala-tres\despachante_gemini.py` (unico arquivo de codigo editavel)
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Vigia do Copilot, tasks do Rocky e qualquer outro despachante: nao tocar
- Qualquer task real em `aprovadas\`, `rascunho\`, `falhou\`, `review\`, `done\` ou `canceladas\`: teste so com arquivo temporario fora das pastas de estado
- Cascata (modelos, esperas 20/50/80, teto 4), filtros e ordem numerica de `pending()`: intactos
- Notas que nao sejam RESULT de erro do despachante (ajuste, review, cancelamento): nunca remover

## Exact Requirements

1. Backup datado de `despachante_gemini.py` antes de editar, sem colidir: `despachante_gemini.py.bak-pre-ultimo-erro-2026-12-13-HHMM`.
2. Em `finish()`, quando o novo RESULT for de erro (`status: ERRO`), remover do arquivo da task os blocos anteriores `## RESULT (despachante_gemini.py)` com `status: ERRO`, mantendo somente o novo. Bloco vai do cabecalho `## RESULT` ate o proximo cabecalho `## ` ou o fim do arquivo.
3. RESULT de sucesso nao apaga historico de erro anterior alem do comportamento atual, e nota de ajuste/review/cancelamento nunca e removida, esteja antes ou depois dos erros.
4. Contador simples no novo RESULT de erro: linha `erros anteriores removidos: N`, com N igual aos blocos apagados nesta anotacao, para o historico nao sumir sem rastro.
5. Testes sem disparar o Gemini e sem tocar em task real: arquivo temporario com cabecalho de task, dois RESULT de erro antigos, uma nota de ajuste e chamada da funcao provando que sobra so o erro novo mais a nota; segundo teste com RESULT de sucesso provando que nada e apagado alem do esperado. `py_compile` rc=0 e `--dry-run` rc=0 sem despacho.
6. RESULT neste arquivo com backup, saidas dos testes e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Task do Gemini que falha repetido fica com um unico RESULT de erro, o ultimo, com contador dos removidos.
- Notas de ajuste/review/cancelamento preservadas; sucesso nao apaga historico.
- Copilot e Rocky intactos; cascata, filtros e ordem numerica intactos.
- py_compile rc=0, dry-run sem despacho, nenhuma task real tocada em teste.

## Stop Criteria

- Se `finish()` no disco nao anotar RESULT do jeito descrito, parar e reportar sem editar.
- Se o backup falhar, nao editar.
- Se qualquer teste falhar, restaurar o backup, registrar no RESULT e mover para `review\`, sem segunda correcao.
- Um erro so: nao inventar outra limpeza nem aplicar a regra fora do despachante do Gemini.


## RESULT (Rocky)
- status: OK (aguardando review da Muse)
- backup: C:\Users\joaoc\sala-tres\despachante_gemini.py.bak-pre-ultimo-erro-2026-12-13-0644 (15919 bytes, antes da edicao, sem colisao)
- mudanca: helper _remover_result_erros_anteriores() + finish() em C:\Users\joaoc\sala-tres\despachante_gemini.py; RESULT novo com status: ERRO remove blocos anteriores "## RESULT (despachante_gemini.py)" com "- status: ERRO" (bloco ate o proximo "## " ou fim do arquivo) e acrescenta a linha "erros anteriores removidos: N"; sucesso nao apaga historico; notas com outro cabecalho nunca removidas. Diff contra o backup restrito a area do finish(): cascata (20/50/80, teto 4), filtros e ordem numerica intactos; Copilot e Rocky nao tocados.
- teste 1 (arquivo temporario fora das pastas de estado, sem disparar o Gemini): task falsa com nota de ajuste, dois RESULT de erro antigos e nota de review; finish() de erro deixou so o erro novo, notas preservadas, linha "erros anteriores removidos: 2" presente. Saida: teste1 OK
- teste 2 (temporario): RESULT de sucesso sobre erro antigo preservou o historico e a nota, sem linha de contador. Saida: teste2 OK / TODOS OS TESTES OK
- py_compile rc=0; --dry-run rc=0 sem despacho (cascata gemini-3.5-flash-lite -> gemini-3.1-flash-lite, esperas 20 -> 50 -> 80, max chamadas 4)
- nenhuma task real tocada em teste
- horario America/Sao_Paulo: 2026-12-13 06:45:50
