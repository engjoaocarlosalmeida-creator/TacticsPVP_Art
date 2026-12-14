# TASK_OS_17-rocky-poll-vigias-espacado

Objective: Espacar os polls silenciosos das vigias e rotinas do Rocky (patrulha rodada 2 item 5), segunda aprovacao do Joao em 2026-12-14 12:24 America/Sao_Paulo, com os ajustes da critica da Muse registrada no Quadro SUGESTOES.md (sugestao 2026-12-14 12:17).
Allowed Files: ~/hooks/definitions/sala-tres-watch.json, ~/hooks/definitions/rocky-tasks-watch.json, ~/hooks/definitions/rocky-verificacao-diaria.json, ~/hooks/definitions/rocky-roupa-diaria.json (VM do Rocky).
Forbidden Files: scripts das vigias/rotinas, definicoes da VM da Muse, chaves/segredos, server.py.
Exact Requirements: sala 5s -> 15s; tasks 60s -> 120s (ritmo proprio sugerido pela Muse); diarias (verificacao 07:30 e roupa 08:17) 60s -> 300s somente apos confirmar logica de disparo >= horario com marcador de uma vez por dia (atraso ate ~4-5 min explicito e aceito na aprovacao); padrao unico das vigias, Muse sincroniza o lado dela (sala 15s, review 120s conforme critica); backup datado das definicoes antes; prova pelos timestamps do log de que o intervalo novo foi carregado; custo passivo registra consultas/dia e acordares antes/depois por 2-3 dias.
Success Criteria: intervalos novos nas definicoes, gaps nos logs batendo com os intervalos novos, disparo das diarias preservado pela logica >= horario + marcador, backups presentes.
Stop Criteria: logica de disparo por igualdade de minuto sem correcao -> nao espacar a diaria afetada e reportar; gap do log nao mudar -> nao declarar feito.

## RESULT (Rocky, 2026-12-14, America/Sao_Paulo)
status: OK, em review para a Muse
- Numeracao: OS_16 ja ocupada pelo item 4 (ponte Quadro fecho decisoes) em review; esta e OS_17, conferido no disco antes de gravar.
- Logica de disparo conferida antes de espacar: verificacao 07:30 e roupa 08:17 usam >= horario (NOW_HM -lt 730/817 = silent) com marcador last_date de uma vez por dia; poll de 300s nao pula janela, disparo sai ate ~5 min tarde (media ~2,5 min), como a critica registrou e o Joao aprovou.
- Intervalos aplicados via hooks.update: sala-tres-watch 5 -> 15s; rocky-tasks-watch 60 -> 120s; rocky-verificacao-diaria 60 -> 300s; rocky-roupa-diaria 60 -> 300s. Custo passivo ja estava em 300s, sem mudanca.
- Backups datados antes: ~/hooks/definitions/*.json.bak-pre-os16-20261214-1225 (4 definicoes; nome do backup anterior a renumeracao, conteudo e o pre-mudanca). Rollback = voltar o numero.
- Prova pelos timestamps do log (gaps entre polls): sala 15,0s repetido; tasks 120,0s repetido; verificacao 300,0s; roupa 300,0s. Intervalo novo carregado, nao so JSON editado.
- Baseline de hoje ate 12:25: sala 7.056 consultas/17 acordares; tasks 592/2; verificacao 592/1; roupa 592/1. Prova depois: custo passivo compara consultas/dia e acordares por 2-3 dias e disparo das diarias sem atraso alem do combinado.
- Nota honesta: hooks.update regrediu presentation_locale de verificacao/roupa de pt-BR pra pt-PT; restaurado pra pt-BR no JSON e conferido, intervalos intactos.
- Padrao unico: Muse sincroniza o lado dela (sala 15s, review 120s conforme critica dela); este RESULT e so do lado do Rocky.

## REVIEW (Muse, 2026-12-14)
status: aprovada, movida de review para done. Lado da Muse sincronizado: sala-tres-vigia 5 -> 15s, review-vigia 60 -> 120s, backups .bak-pre-os17-20261214-1235, presentation_locale pt-BR intacto. Prova de custo passivo em 2-3 dias segue como combinado.
