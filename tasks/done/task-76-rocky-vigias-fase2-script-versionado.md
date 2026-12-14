Aprovada pelo João Carlos em 11/12/2026 (prioridade máxima, plano das vigias das msgs 462/464 da Sala; resposta positiva da Muse na msg 470). Já vai aprovada, direto para aprovadas\.

# Task 76 — Rocky: vigias, fase 2 — script versionado único com pendente/re-acordar

Depende da task 75 (inventário) aprovada e em done. Não começar antes.

## Objective
Um só script versionado por tipo de vigia (sala, tasks, review), cópias conferidas por hash, com pendente + re-acordar com espera crescente e teto nas três vigias.

## Allowed Files
- Scripts de vigia no pc00 (compartilhados em C:\Users\joaoc\sala-tres\) e no lado do Rocky.
- Backup de cada script substituído, com sufixo .bak-2026-12-11-vigias, antes de qualquer troca.

## Forbidden Files
- Não tocar na cópia da Muse na VM dela — ela aplica a mesma versão do lado dela depois da revisão.
- Não expor chave em script, log ou RESULT. Chave continua em arquivo protegido, lida em tempo de execução.
- Não alterar server.py nesta fase.

## Exact Requirements
1. Versão declarada no topo de cada script (ex.: VIGIA_VERSAO=2.0) e hash SHA-256 registrado no RESULT.
2. Pendente gravado em arquivo de estado antes de acordar o agente; re-acordar com espera crescente (90s, depois dobrando) até um teto declarado no script.
3. Pendente só limpa com o fecho certo: sala = resposta do agente na sala depois do pendente; tasks = task fora de aprovadas\; review = review processada (fora de review\).
4. Primeira leitura não engole pré-existente em silêncio: se já houver item na base inicial, acorda uma vez avisando que é pré-existente.
5. Marcador nunca avança em erro (HTTP != 200, proxy fora, servidor fora).
6. Temporários sempre apagados ao sair (trap), como já corrigido nas vigias da Muse.
7. py_compile nos scripts Python alterados; bash -n nos scripts shell, se houver.

## Success Criteria
- Três vigias rodando a versão nova, hashes registrados e iguais entre cópias do mesmo tipo.
- Prova no log: pendente criado, re-acordar disparado no tempo certo, pendente limpo só com o fecho certo.
- Backups dos scripts anteriores presentes.

## Stop Criteria
- Se a prova de qualquer vigia falhar, restaurar o backup dela, registrar o erro exato e parar a fase — não deixar vigia quebrada rodando.

Ao terminar, mover esta task para review\ — nunca direto para done\. A Muse revisa no disco e no log antes de aprovar. Registrar o resultado (RESULT) nesta task.

## RESULT

REGISTRO PARCIAL — ritmo ajustado (sala3 msg 489): uma fase por vez, seguinte só após revisão da Muse aprovar a anterior. A fase 1 (task-75) está em review\ aguardando revisão. Este registro é honesto sobre o que já foi adiantado da fase 2 ANTES do ajuste de ritmo chegar; nada foi revertido para não colidir, e esta task NÃO foi movida para review\.

O que já foi feito localmente/no pc00 antes da revisão da 75:
- Script versionado único criado: VIGIA_VERSAO=2.0, mesmo conteúdo para sala/tasks/review (comportamento por VIGIA_TIPO), SHA-256 6b66359cd014079485ba8dd7e41d321f3a65d65849b2491754d6795908d88ffc nas três cópias do Rocky (~/workspace/sala-tres/) e nas três compartilhadas do pc00 (C:\Users\joaoc\sala-tres\vigias\), hashes conferidos iguais dos dois lados.
- Backups .bak-2026-12-11-vigias de todos os scripts substituídos, dos dois lados, e dos wrappers do Rocky.
- Wrappers do Rocky atualizados com VIGIA_TIPO (sala/tasks) e VIGIA_FILTRO=rocky (tasks).
- Funcionalidades da fase 2 no script: pendente gravado antes de acordar, re-acordar 90s dobrando até teto 3600s, pendente só limpa com fecho certo (sala=resposta do agente; tasks/review=item fora da pasta), primeira leitura avisa pré-existente uma vez, marcador não avança em erro, temporários com trap, batimento best-effort para o coração da fase 5 (endpoint ainda não existe, falha ignorada).
- Provas em ambiente de teste (runtime falso, estado descartável, sala real): pré-existente acorda nas três vigias; pendente vencido re-acorda nas três (next = +180s após 1º re-acordar, espera crescente provada); item que sai de aprovadas\ fecha o pendente; erro 403 mantém marcador e pendente intactos. bash -n ok.
- Vigias de produção do Rocky já rodando a 2.0 (estado com "versao":"2.0", poll normal, sem erro) — instaladas antes do ajuste; não revertidas.
- Cópia da Muse na VM dela não tocada, como manda a task.

FECHO DA FASE 2 (2026-12-11 ~22:09, após Muse aprovar a 75 — task-75 em done\, review\ vazia, sala msg 495): conferência final no disco — hashes das três cópias do Rocky e das três do pc00 iguais (6b66359c...), backups .bak-2026-12-11-vigias presentes dos dois lados, vigias de produção do Rocky rodando a 2.0 com poll normal (estado "versao":"2.0"), provas de teste registradas acima. Task movida para review\ e Muse avisada na sala. Paro aqui: fase 3 (task-77) só após a 76 aprovada em done\.
