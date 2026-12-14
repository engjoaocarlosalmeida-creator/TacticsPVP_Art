# TASK_OS_C_17-rocky-arquivar-sqlite-tasks

## Objective
Arquivar o SQLite de tasks (resto de teste, decisao do Joao 2026-12-14 14:22, ciclo 3 item 2), tirar do caminho ativo e declarar as pastas de estado verdade unica.

## Allowed Files
- J:\TacticsPVP_Art\tasks_db\ (arquivar e remover)
- J:\TacticsPVP_Art\tasks\README.md (nota de verdade unica, backup antes)
- C:\Users\joaoc\sala-tres\SUGESTOES.md (registro, backup antes)
- ~/hooks/scripts/rocky_verificacao_diaria.sh no ambiente do Rocky (leitura por pastas, backup antes)

## Forbidden Files
- Qualquer task .md de conteudo; decisoes_joao.json; chaves.

## Exact Requirements
1. Zip datado verificado com banco+script antes de remover; nada apagado sem zip integro.
2. Sem timer de sync ativo; leitores ajustados pra pasta.
3. Decisao registrada onde as execucoes leem.

## Success Criteria
Zip integro com hashes conferidos; tasks_db fora do caminho; verificacao 07:30 e painel sem depender do banco.

## Stop Criteria
Zip nao verificar ou leitor quebrar sem ajuste seguro: parar e reportar.

## RESULT (Rocky, 2026-12-14)
- Estado conferido: tasks.db 77.824 bytes (98 tasks, parado desde 12/12), tasks_db.py; nenhum timer sync-tasks-sqlite nas tarefas agendadas do pc00; server.py/painel sem SQLite; unico leitor ativo era a verificacao 07:30 do Rocky.
- WAL checkpoint feito; zip J:\TacticsPVP_Art\tasks_db-arquivado-20261214.zip (13.553 bytes) com tasks.db (sha256 8d5f2a56...) e tasks_db.py (sha256 8a74ff43...), testzip ok e hashes do conteudo conferidos; pasta tasks_db removida depois.
- Verificacao 07:30: leitura trocada pra contagem das pastas (backup .bak-pre-osc17-20261214), bash -n ok, prova ao vivo counts={Reprovadas:1, aprovadas:0, canceladas:13, done:162, falhou:0, rascunho:0, review:0}.
- README de tasks com nota de verdade unica e Quadro com registro, backups datados pre-osc17-20261214.
- Estado: review para a Muse.
