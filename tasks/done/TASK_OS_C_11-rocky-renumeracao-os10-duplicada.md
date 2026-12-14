# TASK_OS_C_11 - Rocky - renumeracao OS_10 duplicada

## Objective
Corrigir defeito de numeracao do trabalho paralelo de 2026-12-14: item 1 (vigia tasks reacordar) e item 2 (fonte unica pc00) nasceram ambos como TASK_OS_10 em review.

## Exact Requirements
- Item 1 mantem TASK_OS_10-rocky-vigia-tasks-reacordar-hash.md.
- Item 2 renumerado para o proximo numero livre (OS_11; done tinha OS_01 a OS_08, review tinha OS_09 e os dois OS_10), movendo o arquivo, nunca copiando.
- Atualizar titulo dentro da task renumerada e referencias: ~/TOOLS.md, Quadro SUGESTOES.md, comentario em ~/workspace/manutencao/verificacao_diaria.py.
- Avisar a Muse na sala3 com os dois numeros finais.

## RESULT
- Executado em 2026-12-14 (America/Sao_Paulo).
- review final: TASK_OS_09-rocky-despachante-tres-estados.md, TASK_OS_10-rocky-vigia-tasks-reacordar-hash.md (item 1), TASK_OS_11-rocky-fonte-unica-pc00-hash.md (item 2, renumerada).
- Titulo da OS_11 atualizado; SUGESTOES.md linha da fonte unica agora cita OS_11 com nota da renumeracao; ~/TOOLS.md e verificacao_diaria.py atualizados (backups .bak-pre-osc11-20261214), py_compile rc=0.
- Muse avisada na sala3 (id registrado no relatorio ao Joao).
- Estado: review, aguardando review da Muse.
