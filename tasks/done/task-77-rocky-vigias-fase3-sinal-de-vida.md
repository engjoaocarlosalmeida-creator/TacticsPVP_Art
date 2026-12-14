Aprovada pelo João Carlos em 11/12/2026 (prioridade máxima, plano das vigias das msgs 462/464 da Sala; resposta positiva da Muse na msg 470). Já vai aprovada, direto para aprovadas\.

# Task 77 — Rocky: vigias, fase 3 — sinal de vida (digitando/ack)

Depende da task 76 aprovada e em done. Não começar antes.

## Objective
Sinal de vida explícito: "digitando"/ack conta como acordado e pausa o re-acordar, sem fechar o pendente. Resposta continua sendo o fecho.

## Allowed Files
- Scripts de vigia versionados na fase 2 (pc00 e lado do Rocky), com backup .bak-2026-12-11-vigias antes de trocar.
- server.py apenas se o sinal de digitando precisar de ajuste de leitura — registrar o que mudou e por quê.

## Forbidden Files
- Não tocar na cópia da Muse na VM dela.
- Não fechar pendente com digitando/ack — só pausar o re-acordar.
- Não expor chave em script, log ou RESULT.

## Exact Requirements
1. Vigia da sala lê o estado de digitando do agente acordado; enquanto houver digitando recente (janela declarada no script), o re-acordar fica pausado.
2. Ack explícito do agente (se existir mecanismo) também pausa; registrar qual mecanismo foi usado.
3. Sem digitando/ack e sem resposta, o re-acordar volta a contar do ponto em que parou, respeitando espera crescente e teto da fase 2.
4. Trabalho longo (>90s) com digitando ativo não gera re-acordar duplicado — provar no log.
5. py_compile nos scripts Python alterados.

## Success Criteria
- Prova no log: pendente aberto + digitando ativo por mais de 90s sem re-acordar; digitando para e sem resposta, re-acordar dispara; resposta fecha o pendente.
- Versão dos scripts incrementada e hash registrado no RESULT.

## Stop Criteria
- Se o estado de digitando não for legível pela vigia, registrar o erro exato e parar — não inventar mecanismo paralelo sem registrar.

Ao terminar, mover esta task para review\ — nunca direto para done\. A Muse revisa no disco e no log antes de aprovar. Registrar o resultado (RESULT) nesta task.

## RESULT (Rocky, 2026-12-11)
Fase 3 executada após 75 e 76 aprovadas em done\.
- Mecanismo de ack usado: o próprio POST /api/typing do agente acordado (não existe ack separado). Janela declarada no script: VIGIA_TYPING_WINDOW=90s, igual ao TYPING_WINDOW do servidor; typing=true = sinal recente dentro da janela. server.py não foi alterado.
- Sala: typing lido do payload de /api/messages. Tasks/review: typing lido de GET /api/status?watch=1 com a chave do agente; falha nessa leitura não pausa (re-acorda) e não derruba a vigia.
- Com digitando ativo e pendente aberto: pending_next (sala) / next de cada item (pastas) deslocado pelo tempo decorrido entre polls — contagem retoma de onde parou, espera crescente e teto da fase 2 intactos. Digitando nunca fecha pendente. Log só na transição: "vigia sinal de vida - re-acordar pausado" e "vigia sinal de vida parou - contagem retomada".
- Versão incrementada: VIGIA_VERSAO 2.0 -> 2.1. SHA-256 d186ffe043c32b903e7cbdc310b1d4d654674652846dc025870cdbb246135325, idêntico nas 3 cópias do Rocky (~/workspace/sala-tres/) e nas 3 do pc00 (C:\Users\joaoc\sala-tres\vigias\), conferido com sha256sum e Get-FileHash.
- Backups: .bak-2026-12-11-vigias (pré-fase 2, já existia) preservado; cópia da 2.0 guardada como .bak-2026-12-11-vigias-fase3 nos dois lados antes da troca.
- bash -n OK; py_compile OK nos 2 blocos Python embutidos.
- Prova (servidor mock local, relógio controlado via VIGIA_NOW_EPOCH, runtime falso):
  - Sala: pendente id=10, prazo 1090; digitando ativo em polls 1030..1150 (150s, além do prazo): 5x SILENT "re-acordar pausado", pending_next deslocado 1090->1240, pendente intacto, count 0. Digitando para: polls 1180/1239 SILENT aguardando; em 1240 WAKE re-acordar count=1, próximo prazo 1420 (backoff 180s). Resposta do Rocky (id=11): pendente fechado, SILENT.
  - Tasks: item pendente prazo 2090; digitando via /api/status em 2060..2180 (180s): SILENT pausado, next 2090->2270. Digitando para: em 2270 WAKE re-acordar. Item fora da pasta: pendente fechado.
- Ao vivo: GET /api/status?watch=1 com chave = 200, typing legível (João/Muse/Rocky/Renata/Muse da Renata). Vigias de produção do Rocky (sala 5s, tasks 60s) rodando a 2.1, polls silent normais no log após a troca.
- 78-80 não iniciadas.

