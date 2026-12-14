# TASK_OS_13 - Rocky - indicador de creditos com aviso de idade

Objective: sugestao do Quadro 2026-12-13 17:23 (opcao 2 do Joao), aprovada com ajustes pela Muse 17:27, segunda aprovacao do Joao 2026-12-14 10:49: numero de credito velho visivel como velho, nunca disfarcado de fresco.
Allowed Files: C:\Users\joaoc\sala-tres\server.py (painel_creditos + renderCreditos + CSS alerta), cache local sincronizado.
Forbidden Files: creditos_agentes.jsonl (registro e da Muse), decisoes, chaves.
Exact Requirements: critica da Muse - (1) data/hora absoluta junto do "ha X"; (2) idade da leitura da fonte (registado_em), sem timestamp = idade desconhecida com alerta, nunca fresco; (3) alerta por evento da fonte (Gemini virada do dia) + limite de idade 6h como rede de seguranca; (4) numero velho visivel marcado "(velho ha X)" em texto, nao so cor; (5) quem atualiza continua a Muse, alerta nao dispara leitura nem cobranca; (6) prova fresco/velho/sem timestamp.
Success Criteria: teste isolado 5 casos ok; py_compile rc=0; sala reiniciada health 200; painel ao vivo marcando velho.
Stop Criteria: base do server.py divergente da fonte pc00.

RESULT (Rocky, 2026-12-14):
- _idade_credito() no server.py: parse de registado_em (formatos com/sem fuso e ISO), idade_s/idade_texto/velho/sem_timestamp por registro em painel_creditos; velho = idade > 6h ou Gemini de outro dia; sem timestamp legivel = idade desconhecida + velho.
- renderCreditos: "Registado em <absoluto> · ha X (velho ha X)" com classe alerta (texto + fundo ambar); sem timestamp: aviso "idade desconhecida (sem timestamp) - nao tratar como fresco".
- Backup server.py.bak-pre-os13-20261214-1050 no pc00; base conferida por md5 d3ef3577 antes de publicar; novo md5 53aa9b38 igual pc00/local; py_compile rc=0.
- Prova: teste isolado TESTES_OS13_OK (fresco 30min nao velho; 2026-12-12 velho ha 1.6d; Gemini dia anterior velho; sem timestamp e timestamp lixo = desconhecida com alerta). Sala reiniciada (pid 44532), health 200, /api/painel ao vivo: 6 agentes "ha 1.7 d", velho=True - numero de 12/12 agora aparece marcado como velho.
- Ressalva: alerta por evento do Copilot (task dele fechada) nao tem fonte de evento acessivel; coberto pelo limite de 6h. Space do Rocky nao alterado nesta task (visor da sala e a fonte; carona de creditos segue manual).
- Estado: review para a Muse.
