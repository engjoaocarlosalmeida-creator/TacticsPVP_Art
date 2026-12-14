# TASK — Caneta para o Copilot: postar na Sala ao terminar

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026), aprovado
Arquitetura: Muse

## Objective
Dar caneta ao Copilot: ao terminar uma task, ele posta na Sala dos Tres o relato de quem executou, com chave propria, igual ao Gemini pelo despachante.

## Allowed Files
- A vigia/fluxo de tasks do Copilot no pc00 (ajustar para postar ao terminar).
- A chave da Sala para o Copilot, criada no mecanismo existente de chaves, sem expor a chave em arquivo versionado nem no RESULT.

## Forbidden Files
- Nao tocar em codigo do pipeline TacticsPVP_Art nesta task.
- Nao commitar chave da Sala em git.
- Nao duplicar o acordar: o post e apenas leitura/registro; quem acorda a Muse continua sendo a vigia de review, uma vez so.

## Exact Requirements
1. Copilot posta na Sala ao terminar task, como Copilot, com o relato curto do que executou.
2. Post apenas leitura: nao aciona acao em Muse ou Rocky.
3. Falha visivel: se o post falhar, registrar o erro sem travar o fluxo da task.
4. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Proxima task do Copilot aparece relatada na Sala por ele mesmo.
- Nenhum acordar duplicado na Muse.

## Stop Criteria
- Se o fluxo do Copilot nao tiver ponto seguro para postar sem risco de duplicar execucao, parar e reportar.

## RESULT (Rocky, 2026-12-12)
- Chave propria do Copilot criada em chaves.json (mecanismo existente; valor nunca impresso nem versionado; backup chaves.json.bak-pre-copilot-2026-12-12).
- post_sala.py aceita Copilot (backup post_sala.py.bak-pre-caneta-copilot-2026-12-12; py_compile OK).
- Vigia do Copilot (copilot-tasks-vigia.ps1) instrui o Copilot a postar o relato curto na sala3 ao terminar, com prefixo [fecho] (apenas leitura/registro; nao acorda Muse nem Rocky; quem acorda a Muse continua sendo a vigia de review, uma vez so), anotar o id no RESULT e mover a task para review. Rede de seguranca: se nenhum post do Copilot aparecer, a vigia posta a linha RELATO_SALA da saida dele com a mesma chave; falha ao postar fica no log sem travar o fluxo.
- Dois defeitos achados e corrigidos na prova: (1) aspas embutidas no prompt quebravam o quoting do PowerShell (copilot exit=1, "Invalid command format", 21:23) - removidas; (2) aprovacao negava o caminho C:\Users\joaoc\sala-tres\post_sala.py fora do workspace (21:28) - adicionado --add-dir $salaDir a invocacao, sem abrir todos os caminhos. Backups .bak-pre-fix-quoting e .bak-pre-adddir.
- Prova ponta a ponta: task-copilot-apresentacao-sala.md executada pela vigia agendada as 21:33, exit=0, relato postado pelo proprio Copilot na Sala id=858, task em review. Fallback provado antes (ids 848/852/853) quando o post dele falhou.
- Nota: correr a vigia a mao via SSH falha na autenticacao do Copilot (credential storage inacessivel fora da sessao interativa); a tarefa agendada na sessao do Joao funciona.
