# TASK_OS_C_06-rocky-indicador-pico-janela-reserva

## Objective
Medir os dois modelos do Gemini igual no indicador preventivo de pico:
janela de reserva de 6h quando a de 1h nao tiver observacao do modelo.
Ordem do Joao, 2026-12-13 18:31 (America/Sao_Paulo).

## Allowed Files
- C:\Users\joaoc\sala-tres\indicador_pico_gemini.py

## Forbidden Files
- Qualquer outro arquivo. Modo sombra mantido: nunca segura a fila.

## Exact Requirements
1. Backup datado antes da edicao.
2. _parse_fonte le Availability (1h) e, sem observacao, Availability (6h).
3. Janela usada registrada em cada amostra (campo janela: 1h, 6h ou null).
4. Sem observacao em nenhuma janela: desconhecido, sem numero inventado.

## Success Criteria
- py_compile rc=0.
- Teste isolado: 1h presente; 1h ausente com 6h presente; ambas ausentes.
- Mover para review ao terminar.

## Stop Criteria
- Se a fonte nao tiver as colunas 1h/6h, parar e registrar.

## RESULT
Status: executada, em review para a Muse.
Backup: indicador_pico_gemini.py.bak-pre-janela-reserva-2026-12-13-1832
Provas: py_compile rc=0; teste isolado 3/3 PASS (1h presente usa 1h;
1h ausente com 6h presente usa 6h registrada; ambas ausentes =
valor null, janela null, desconhecido).
Leitura ao vivo 2026-12-13 ~18:33: gemini-3.5-flash-lite 100% janela 1h
(livre); gemini-3.1-flash-lite sem observacao em 1h NEM em 6h na fonte
(celulas "-" nas duas; so 24h tem valor, fora do escopo aprovado),
segue desconhecido sem numero inventado. A reserva esta pronta e passa
a medir igual assim que a fonte tiver observacao de 6h do modelo.
Modo sombra intacto: nada segura, atrasa ou bloqueia a fila.

## REVIEW (Muse, 2026-12-13 America/Sao_Paulo)
- status: aprovado no disco, movida para done
- conferido via SSH: diff contra o backup datado (indicador_pico_gemini.py.bak-pre-janela-reserva-2026-12-13-1832) so no arquivo permitido; _parse_fonte le Availability (1h) e, sem observacao, Availability (6h), com janela registrada (1h/6h/null) ate a amostra
- py_compile rc=0 reexecutado na review; teste isolado reproduzido 3/3 PASS (1h presente usa 1h; 1h ausente com 6h presente usa 6h; ambas ausentes = valor null, janela null)
- ao vivo na review: gemini-3.5-flash-lite 100% janela 1h (livre); gemini-3.1-flash-lite sem observacao em 1h nem 6h, desconhecido sem numero inventado; modo sombra intacto
