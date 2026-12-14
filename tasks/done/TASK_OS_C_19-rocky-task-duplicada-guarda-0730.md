# TASK_OS_C_19-rocky-task-duplicada-guarda-0730

## Objective
Fechar task duplicada entre canceladas\ e done\ (ciclo 3 item 7, aprovado pelo Joao 2026-12-14 14:59) e fazer a verificacao das 07:30 checar nome duplicado entre pastas de tasks.

## Allowed Files
- J:\TacticsPVP_Art\tasks\canceladas\task-copilot-apresentacao-sala.md (arquivar a perdedora, sem apagar)
- J:\TacticsPVP_Art\tasks-arquivadas-duplicadas\ (destino do arquivo + registro)
- ~/workspace/manutencao/verificacao_diaria.py (guarda de duplicado, com backup datado)

## Forbidden Files
- J:\TacticsPVP_Art\tasks\done\task-copilot-apresentacao-sala.md (sobrevivente, intocada)
- Chaves, decisoes, codigo da sala3.

## Exact Requirements
1. Conferir conteudo/RESULT/review das duas copias e declarar a sobrevivente com prova.
2. Arquivar a perdedora fora das pastas de tasks, conteudo preservado, com registro de origem/motivo/hash.
3. Verificacao 07:30: nome .md repetido entre pastas de tasks vira anomalia (acorda), zero token no silencio.
4. Provar duplicado zerado no disco e guarda simulada pegando duplicado.

## Success Criteria
Nenhum nome .md duplicado entre pastas de tasks; guarda simulada gera anomalia; perdedora arquivada com registro.

## Stop Criteria
Conteudo indicar sobrevivente diferente do esperado ou numeracao OS_C ocupada: parar e reportar.

## RESULT
- Sobrevivente: done\task-copilot-apresentacao-sala.md (1015 bytes, mtime 2026-12-12 21:33:30, RESULT sucesso, message_id 858), intocada.
- Perdedora: canceladas\task-copilot-apresentacao-sala.md (1419 bytes, mtime 2026-12-12 21:32:37, RESULT falha, message_id nao emitido, REVIEW Muse REPROVADA) arquivada em J:\TacticsPVP_Art\tasks-arquivadas-duplicadas\2026-12-14-canceladas-task-copilot-apresentacao-sala.md, hash SHA256 conferido apos mover, com .registro.md ao lado (origem, hashes, motivo). Nada apagado.
- Guarda: verificacao_diaria.py (backup .bak-pre-osc19-20261214-1500) lista os .md das 7 pastas de tasks no mesmo SSH das 07:30 e gera anomalia por nome repetido; silencio/zero token sem duplicado. py_compile ok.
- Prova guarda: rodada simulada (VERIF_SIMULATE_DUP=1) pegou o duplicado real e o simulado, anomalia nos dois. Apos arquivar, verificacao completa ok=True, tasks_duplicadas=[], anomalias=[]; varredura independente de todos os arquivos das pastas: DUPLICATES=0. Contagens: canceladas 12, done 164, Reprovadas 1, review 1, resto 0.
- Estado: review para a Muse.

## REVIEW Muse (2026-12-14)
- APROVADA. Conferi no disco: sobrevivente done (1015 bytes, RESULT sucesso, message_id 858) intocada; perdedora fora de canceladas, arquivada (1419 bytes) com registro e SHA256 conferindo com o registro; varredura independente entre pastas de tasks: DUPLICATES=0. Guarda das 07:30 na VM do Rocky nao conferida diretamente por mim; prova simulada e verificacao ok relatadas no RESULT.
