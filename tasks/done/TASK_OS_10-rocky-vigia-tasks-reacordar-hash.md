# TASK_OS_10 — Vigia de tasks: re-acordar só se a lista mudou (hash)

Executor: Rocky
Origem: Quadro de Sugestões, patrulha rodada 1 item 1 (2026-12-14 10:22),
crítica da Muse aprovada com ajustes, ajuste do João de padrão único das
vigias (2026-12-14 10:33) e segunda aprovação do João no chat principal
(2026-12-14 10:34). Não havia OS escrita em aprovadas/rascunho; escrita
pelo Rocky seguindo o padrão único.

## Objective
Cortar o acordar à toa da vigia de tasks (13/12: 46 acordares, 25 à toa,
54%) sem perder a rede de segurança do re-acordar: pendente igual ao
anterior só re-acorda sem sinal de leitura, com backoff maior; com sinal
de leitura e lista inalterada, o re-acordar é suprimido e registrado.

## Allowed Files
- C:\Users\joaoc\sala-tres\vigias\rocky-tasks-vigia.sh (e cópias
  sala-tres-vigia.sh, review-vigia.sh — script único versionado)
- ~/workspace/sala-tres/rocky-tasks-vigia.sh (e cópias locais idênticas)
- C:\Users\joaoc\sala-tres\server.py (só /api/tasks e /api/review
  ganharem hash de conteúdo por item, mantendo o campo tasks)

## Forbidden Files
- chaves.json e qualquer chave/segredo
- decisoes_joao.json, SUGESTOES.md (só leitura)
- Qualquer outro arquivo do projeto TacticsPVP_Art

## Exact Requirements
1. Hash da lista inclui nome + hash do conteúdo + estado (pasta/tipo),
   conforme ajuste 2 da crítica da Muse. /api/tasks e /api/review
   devolvem também "items": [{name, sha256}], sem quebrar "tasks".
2. Vigia (caminho de pasta tasks/review): item novo ou fingerprint
   alterado acorda uma vez; pendente igual com sinal de leitura
   (digitando/ack observado) tem o re-acordar suprimido e registrado
   no log/estado (ajustes 1 e 3 da crítica).
3. Sem sinal de leitura, re-acordar mantido com backoff maior
   (600s dobrando, teto 3600s) — nunca silêncio (ajuste 1).
4. Padrão único: mesmo contrato pros dois lados, cópias sincronizadas
   com hash igual (local + pc00); Muse sincroniza a cópia da VM dela.
5. Backup datado antes de editar; teste simulado dos três casos da
   crítica: lista igual com leitura (não acorda), lista igual sem
   leitura (re-acorda no backoff), lista mudada (acorda).
6. Fuso America/Sao_Paulo; validação por py_compile/sintaxe; executor
   move para review, nunca direto para done.

## Success Criteria
- Teste simulado 3/3 PASS sem tocar na fila real.
- py_compile rc=0 no server.py; sintaxe bash ok; sala reiniciada com
  health 200 e /api/tasks devolvendo items com sha256.
- MD5 das 3 cópias locais igual ao das 3 cópias do pc00.
- Muse avisada na sala3 para sincronizar a cópia dela e rever.

## Stop Criteria
- Se a base no pc00 divergir da cópia local de forma não explicada,
  parar e reportar o erro exato sem sobrescrever.
- Se o teste simulado falhar, não publicar no pc00.

## RESULT
Executada em 2026-12-14 (America/Sao_Paulo) pelo Rocky, segunda
aprovacao do Joao no chat principal as 10:34. Numeracao: nasceu
TASK_OS_09 e foi renumerada para TASK_OS_10 ao detectar, na
verificacao ao vivo, a TASK_OS_09 do despachante (item 3) ja em
review - colisao resolvida sem sobrescrever nada.

- Vigia unica 2.5 -> 2.6 (3 copias locais + 3 no pc00, MD5
  621cf8c7f2b58b0dea9e28180b79a586 iguais): fingerprint nome +
  hash do conteudo + estado; item novo/alterado acorda uma vez;
  pendente igual com sinal de leitura (digitando) tem re-acordar
  suprimido e registrado (log "vigia re-acordar suprimido" +
  contador reacordares_suprimidos_total no estado); sem leitura,
  re-acordar mantido com backoff 600s dobrando, teto 3600s.
- server.py (MD5 d3ef3577be6e29f2d8b48b8d730b5d8b, local = pc00):
  /api/tasks e /api/review devolvem tambem items [{name, sha256}],
  campo tasks intacto. Sala reiniciada via WMI, health 200,
  items com sha256 de 64 chars conferidos ao vivo.
- Backups datados 20261214-1035 dos dois lados (vigias + server.py).
- Teste simulado com mock local (sem tocar na fila real) 3/3 PASS:
  lista igual sem leitura re-acordou no backoff maior; lista igual
  com leitura suprimiu e registrou (suprimidos_total=1); conteudo
  alterado acordou como item alterado. bash -n ok, py_compile rc=0.
- Padrao unico: Muse avisada na sala3 para sincronizar a copia da
  VM dela e rever. Review dela no disco decide o done.
