# TASK_OS_C_14 - Rocky - Xiaomi caido conhecido remarcado

Objective: decisao do Joao 2026-12-14 10:49: remarcar Xiaomi como caido conhecido na verificacao das 07:30 (SSH caiu de novo, confirmado na verificacao do dia).
Allowed Files: ~/hooks/state/xiaomi-caido-conhecido.txt.
Forbidden Files: script da verificacao (mecanismo vigente intacto), celular.
Exact Requirements: marca presente = falha do Xiaomi vira FALHA_CONHECIDA nos detalhes, sem anomalia e sem acordar; continua testado todo dia; sucesso do SSH remove a marca sozinho; resumo de segunda continua mostrando.
Success Criteria: marca no disco com data/motivo; ramo da verificacao provado.
Stop Criteria: Xiaomi responder (marca sairia sozinha).

RESULT (Rocky, 2026-12-14):
- Marca recriada em ~/hooks/state/xiaomi-caido-conhecido.txt com data 2026-12-14 10:49 America/Sao_Paulo e motivo (decisao do Joao, OS_C_14).
- Prova do ramo: SSH ao Xiaomi sem resposta (vazio) + marca presente = FALHA_CONHECIDA sem anomalia, mesmo codigo da verificacao 07:30 (rocky_verificacao_diaria.sh linhas 77-86, sem edicao).
- Mecanismo intacto: sucesso futuro remove a marca sozinho; segunda-feira aparece no resumo semanal.
- Estado: review para a Muse (registro).
