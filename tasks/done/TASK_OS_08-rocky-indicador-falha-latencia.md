# TASK_OS_08 - Rocky - Indicador de pico: desenho falha x latencia

## Objective
Ajustar o indicador de pico do Gemini ao desenho aprovado pelo Joao em 13/12/2026: medir 30 ocorrencias de falha por modelo, cada uma com a latencia do modelo no momento, para diagnosticar se a falha e do sinal ou do nosso sistema. Modo sombra continua: nunca segura, atrasa ou bloqueia a fila.

## Contexto do desenho (palavras do Joao)
O sinal de latencia e individual para cada modelo; medir apenas um e aferir pelos dois modelos perde metade da visao. O plano e medir 30 ocorrencias de falha e olhar para esse numero de latencia: se falhar muitas vezes quando a latencia estiver baixa, nosso sistema esta bom e a culpa e do sinal; se falhar mesmo quando a latencia estiver boa, e problema do nosso sistema.

## Allowed Files
- C:\Users\joaoc\sala-tres\indicador_pico_gemini.py
- C:\Users\joaoc\sala-tres\despachante_gemini.py (somente o ponto que registra amostra no indicador)
- C:\Users\joaoc\sala-tres\server.py (somente o cartao do indicador na secao Creditos)
- C:\Users\joaoc\sala-tres\indicador_pico_gemini.jsonl (somente acrescentar; nao reescrever amostras antigas)

## Forbidden Files
- Nao segurar, atrasar ou bloquear fila em nenhuma hipotese.
- Nao apagar nem reescrever amostras ja registradas.
- Nao tocar vigias, Decisoes, Quadro ou creditos fora do cartao do indicador.

## Exact Requirements
1. Contagem por modelo: 30 ocorrencias de falha por modelo (gemini-3.5-flash-lite e gemini-3.1-flash-lite), separadas. Falha = 503/429 e demais erros de execucao registrados pelo despachante, com tipo do erro guardado.
2. Cada ocorrencia registra: horario America/Sao_Paulo, modelo, task, tipo de erro, posicao na cascata e a latencia/sinal do modelo no momento da falha, com a idade e a janela da observacao.
3. Leitura do diagnostico no cartao da Sala, secao Creditos: por modelo, quantas falhas com latencia baixa e quantas com latencia boa, e a conclusao provavel nos termos do desenho: concentra em latencia baixa = sistema bom, culpa do sinal; falha com latencia boa = problema nosso. Sem veredito automatico de aprovacao: o fechamento e decisao do Joao.
4. Remover do cartao e do veredito o minimo de 10 previsoes de congestionado e o indice de confianca de previsao; o x/10 sai do cartao.
5. Estado observando enquanto nao houver 30 falhas por modelo; ao completar 30+30, estado aguardando decisao do Joao, com o diagnostico pronto para leitura.
6. Backup datado dos arquivos alterados antes de editar; py_compile rc=0; --dry-run do despachante rc=0; testes isolados com registro temporario provando: contagem separada por modelo, falha com latencia baixa e boa classificadas, cartao sem x/10, amostras antigas intactas, modo sombra sem segurar fila.

## Success Criteria
- Indicador conta falhas por modelo ate 30 cada, com latencia do momento registrada.
- Cartao mostra o diagnostico falha x latencia por modelo, sem x/10 e sem indice de previsao.
- Amostras antigas intactas; nenhum comportamento da fila alterado.
- Testes isolados passando e relatados no RESULT.

## Stop Criteria
- Se a latencia por modelo nao estiver disponivel na fonte atual, parar e relatar em review qual fonte falta, sem inventar sinal.
- Se qualquer teste tocar registro real alem de acrescentar, parar e relatar.

RESULT: preencher ao concluir, com arquivos alterados, backups, testes e hashes.

## RESULT (Rocky, 2026-12-13 23:35 America/Sao_Paulo)

Desenho falha x latencia aplicado, modo sombra intacto (nunca segura a fila):
- indicador_pico_gemini.py: conta 30 FALHAS por modelo (503/429 e demais
  erros, tipo_erro guardado; sucesso nao conta, so alimenta o limiar);
  cada falha regista horario America/Sao_Paulo, modelo, task, tipo de erro,
  posicao na cascata e latencia/sinal do momento (valor + janela 1h/reserva
  6h + idade da leitura + latencia media/p50/p95 em segundos da janela 6h
  da API429, quando a fonte expoe; sem observacao = None/desconhecida,
  nunca numero inventado). Classificacao: latencia baixa = sinal abaixo do
  limiar, boa = sinal no limiar ou acima. Diagnostico por modelo nos termos
  do desenho, sem veredito automatico; estado observando ate 30+30, depois
  aguardando decisao do Joao. Removidos minimo de 10 previsoes de
  congestionado, indice de confianca e contingencia do resumo/veredito.
- despachante_gemini.py: so o ponto de registo (log passa a mostrar
  latencia_p50, classe_latencia e tipo_erro); comportamento da fila igual.
- server.py: so o cartao do indicador em Creditos — falhas x/30 por modelo,
  latencia baixa/boa/sem leitura, diagnostico por modelo e latencia p50 no
  sinal; x/10 e indice de confianca fora do cartao. O server em execucao
  pega o codigo novo no proximo arranque (nao reiniciei a Sala).
- indicador_pico_gemini.jsonl: nao tocado (hash antes=depois
  2ddfbc10c95a4982850cf898df455b7d3955ffbac7cddf202c9dd82aacb0681b);
  a falha antiga ja conta (gemini-3.5-flash-lite 1/30, latencia boa).

Backups datados (20261213-233505): indicador_pico_gemini.py.bak-pre-os08-*,
despachante_gemini.py.bak-pre-os08-*, server.py.bak-pre-os08-* em
C:\Users\joaoc\sala-tres\.
Hashes novos (sha256): indicador 40c84164e15b3431dcb4129825c9595023118132f9ab83529612713c2adcc8c9;
despachante fc20fdfca80da9032fd65bb183f465c196a9bba5a94317bcd65c5cbcca0e09ed;
server aa03e37dc068b673c4ec0276ad6c0b06b963d8ed96e41bb3983db86b8fc82b4b.
Testes: py_compile rc=0 (3 arquivos, no pc00); despachante --dry-run rc=0;
teste isolado com registo temporario (local e no pc00) TESTES_OS08_OK —
contagem separada por modelo, falha baixa/boa classificadas, sucesso fora
das 30, 30+30 -> aguardando decisao do Joao, cartao sem x/10/indice,
amostras antigas intactas (so acrescenta), parse de latencia da fonte e
modelo sem observacao = desconhecido. Resumo real lido no pc00: estado
observando; sinal 3.5 = 90.9% 1h, p50 2.1s 6h; 3.1 sem leitura (fonte sem
observacao para ele, como antes).
Nota de leitura: "latencia baixa/boa" segue os termos da task sobre o sinal
do modelo (abaixo do limiar / no limiar ou acima); a latencia em segundos
da fonte fica registada em cada falha para a leitura do Joao/Muse.
