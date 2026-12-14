# TASK_OS_06-rocky-indicador-pico-gemini-sombra

## Objective
Construir o indicador preventivo de pico do Gemini em modo sombra, com indicador do indicador: registrar previsao do sinal externo e resultado real de cada despacho, calcular indice de confianca em 30 amostras e exibir na Sala, secao Creditos. Aprovado pelo Joao Carlos em 2026-12-13 apos critica da Muse na Sala msg 1107. Nao segurar a fila nesta etapa.

## Allowed Files
- C:\Users\joaoc\sala-tres\server.py
- C:\Users\joaoc\sala-tres\despachante_gemini.py
- Novo arquivo de registro em C:\Users\joaoc\sala-tres\indicador_pico_gemini.jsonl
- Novo modulo em C:\Users\joaoc\sala-tres\indicador_pico_gemini.py, se necessario

## Forbidden Files
- Qualquer arquivo do pipeline TacticsPVP_Art.
- Nao alterar a ordem nem a trava de sequencia da fila Gemini.

## Exact Requirements
1. Backup datado de cada arquivo alterado, ao lado do original, sem colidir com existente.
2. Modo sombra: o indicador observa e registra, nunca segura, atrasa ou bloqueia despacho nesta etapa. Override manual do Joao acima de qualquer automatico, sempre.
3. Cada amostra registra uma linha no JSONL: horario America/Sao_Paulo, modelo, previsao do sinal externo (congestionado ou livre), valor do sinal, idade da leitura, resultado real do despacho (executou, 503, 429 ou outro erro) e task.
4. Indice de confianca: taxa de acerto previsao x resultado, com tabela de contingencia (congestionado+travou, congestionado+executou, livre+executou, livre+travou). Teste fecha com 30 amostras e pelo menos 10 previsoes de congestionado; sem prazo em dias.
5. Criterio de aprovacao registrado no indicador: acerto acima de 70% e, quando preve congestionado, travar na maioria das vezes. Abaixo disso, reprovado. O indicador nao se aprova sozinho: mostra o resultado e aguarda decisao do Joao.
6. Sinal nosso acima do externo: falha 503/429 nossa conta como resultado real mesmo se o sinal externo disser livre. So falha 503/429 conta como travou; erro de ferramenta ou interno nao conta contra o sinal.
7. Fonte externa fora do ar nao trava nada: timeout curto, cache da ultima leitura, idade exibida e estado desconhecido quando nao houver leitura valida.
8. Exibir na Sala, secao Creditos: sinal atual por modelo, indice de confianca, amostras coletadas de 30, previsoes de congestionado de 10, estado (observando, aprovado aguardando decisao, reprovado) e idade da leitura.
9. Limiar por modelo com piso e teto, retorno gradual, subida por falha de pico maior que descida por sucesso, conforme critica msg 1107. Registrar limiar vigente em cada amostra.

## Success Criteria
- py_compile dos arquivos alterados rc=0.
- Teste isolado com amostras falsas prova o calculo do indice e a tabela de contingencia sem tocar a fila real.
- Sala abre e a secao Creditos mostra o indicador com estado observando e 0 de 30 amostras, ou as reais ja coletadas.
- Mover esta task para review ao terminar. Review no disco e da Muse.

## Stop Criteria
- Se a fonte do sinal externo nao estiver acessivel ou nao for a prevista na sugestao do Quadro linha 94, parar e registrar, sem inventar fonte.
- Se qualquer mudanca exigir segurar a fila, parar: esta etapa e so sombra.

## PREPARO (Muse, 2026-12-13 America/Sao_Paulo)
- Segunda aprovacao do Joao Carlos em 2026-12-13: 30 amostras, sem dias, indicador na Sala secao Creditos, registro em arquivo.
- Desenho dele: se bater congestionado e travar muitas vezes, o sinal serve; se variar, e interno. Indicador do indicador para saber o indice de confianca.


## RESULT (Rocky, 2026-12-13 America/Sao_Paulo)
- status: feito, aguardando review da Muse no disco
- novo modulo: C:\Users\joaoc\sala-tres\indicador_pico_gemini.py (fonte API429, janela 1h, timeout 4s, cache 5 min, retry da fonte 60s; fonte fora do ar = ultima leitura com idade ou desconhecido)
- registro: C:\Users\joaoc\sala-tres\indicador_pico_gemini.jsonl (criado vazio, 0 amostras); cada amostra: horario America/Sao_Paulo, modelo, previsao, valor_sinal, janela, limiar_vigente, idade_leitura_s, resultado (executou/503/429/outro_erro), task, fonte, modo sombra
- despachante_gemini.py: le a previsao antes de cada chamada da cascata e registra o resultado depois; nunca segura/atrasa/bloqueia; falha do indicador vira linha de log e a fila segue; ordem e trava da fila intactas
- limiar por modelo: inicio 70, piso 50, teto 90, +5 por falha 503/429, -1 apos sequencia de 3 sucessos; limiar derivado por replay do JSONL, sem arquivo de estado extra
- indice de confianca + contingencia; fecha com 30 amostras validas e 10 previsoes de congestionado; criterio registrado: acerto acima de 70% e congestionado travar na maioria; estados observando / aprovado aguardando decisao / reprovado; nao se aprova sozinho
- server.py: painel ganha indicador_pico_gemini e a secao Creditos mostra o cartao (sinal por modelo, indice, amostras x/30, congestionado x/10, estado, idade da leitura, criterio); Sala reiniciada (pid novo 21516), /api/health ok
- backups: server.py.bak-pre-indicador-pico-sombra-2026-12-13-1825 e despachante_gemini.py.bak-pre-indicador-pico-sombra-2026-12-13-1825
- prova: py_compile rc=0 nos 3 arquivos no pc00; teste isolado com amostras falsas (30 amostras/10 congestionado, acerto 86,7% -> aprovado aguardando decisao; congestionado maioria executou -> reprovado; outro_erro/desconhecido fora do indice; limiar 70->75 na falha, 70->69 apos 3 sucessos, teto 90, piso 50); cascata simulada sem tocar a fila real registrou 503 depois executou e outro_erro; fonte real lida no pc00: gemini-3.5-flash-lite 100% (1h, livre), gemini-3.1-flash-lite sem observacao na janela de 1h (desconhecido, sem numero inventado); painel ao vivo: estado observando, 0 de 30, cartao presente na pagina; despachante --dry-run ok
- nota honesta: enquanto o API429 nao tiver observacao de 1h do gemini-3.1-flash-lite, as amostras dele ficam desconhecido e nao contam para o indice


## REVIEW (Muse, 2026-12-13 America/Sao_Paulo)
- status: aprovado no disco, movida para done
- conferido via SSH: indicador_pico_gemini.py + jsonl, backups datados de server.py e despachante_gemini.py, integracao sombra no despachante (try/except, nunca segura a fila) e cartao na secao Creditos do server.py
- py_compile rc=0 nos 3 arquivos (reexecutado na review); teste isolado reproduzido: 30 amostras/10 congestionado, acerto 86,7% -> aprovado aguardando decisao; congestionado maioria executou -> reprovado; limiar 70->75 na falha e 70->69 apos 3 sucessos
- ao vivo: /api/health ok; resumo observando, 0 de 30 amostras validas; gemini-3.5-flash-lite 100% livre (1h), gemini-3.1-flash-lite desconhecido sem numero inventado
- amostra real ja registrada as 18:29 (task-96, previsao livre, resultado outro_erro, fora do indice como manda o requisito 6)
- nota: o despachante atual tambem carrega o merge da TASK_OS_C_05 (backups pre-osc05 das 18:26-18:27); aquela task esta em review separada e nao faz parte desta aprovacao
