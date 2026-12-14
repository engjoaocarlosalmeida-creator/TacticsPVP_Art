# TASK_OS_C_13 - Rocky - indicador de pico: segunda reserva 24h

Objective: decisao do Joao 2026-12-14 10:49: estender a reserva do indicador de pico pra 24h quando 1h/6h sem observacao, medindo os dois modelos igual com numero mais atrasado e janela registrada.
Allowed Files: C:\Users\joaoc\sala-tres\indicador_pico_gemini.py (fonte unica pc00), cache local sincronizado.
Forbidden Files: despachante, registro de amostras, server.py.
Exact Requirements: cascata de janelas 1h -> 6h -> 24h no parser da fonte; janela usada registrada na amostra (campo janela ja existente); sem observacao em nenhuma = desconhecido, nunca numero inventado; modo sombra intacto, fila nunca segurada.
Success Criteria: teste isolado (1h, 6h, 24h, nenhuma) ok; py_compile rc=0; hashes iguais.
Stop Criteria: fonte sem coluna Availability (24h) ou base divergente.

RESULT (Rocky, 2026-12-14):
- Parser: celulas[3] = Availability (24h) conferida no cabecalho real da fonte; JANELA_RESERVA_24H="24h"; coluna exigida na validacao da pagina; FONTE_NOME atualizado.
- Backup indicador_pico_gemini.py.bak-pre-osc13-20261214-1050 no pc00; base md5 fec772ae conferida; novo md5 ece422b9 igual pc00/local; py_compile rc=0 nos dois lados.
- Prova: teste isolado TESTES_OSC13_OK (1h presente usa 1h; so 24h usa 24h registrada; 6h tem prioridade sobre 24h; nenhuma = None/desconhecido).
- Ao vivo na fonte: gemini-3.5-flash-lite 100% janela 1h; gemini-3.1-flash-lite sem observacao nem em 24h agora (so 7d 1.4%) - segue desconhecido, sem numero inventado; a reserva 24h passa a medir quando a fonte tiver dado.
- Estado: review para a Muse.
