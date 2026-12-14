# TASK — Despachante Gemini: circuito task-gemini com teste na Sala

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026), teste aprovado
Arquitetura: Muse

## Objective
Construir o despachante que automatiza tasks com "gemini" no nome e provar o circuito com um teste simples: o Gemini responde uma frase curta de apresentacao e o texto aparece postado na Sala dos Tres.

## Allowed Files
- Novo script do despachante em C:\Users\joaoc\sala-tres\ (nome a escolher pelo Rocky, registrado no RESULT).
- A chave da Sala para postar como Gemini, criada no mecanismo existente de chaves, sem expor a chave em arquivo versionado nem no RESULT.
- A task de teste task-teste-gemini-sala.md em J:\TacticsPVP_Art\tasks\aprovadas\, criada por esta task.

## Forbidden Files
- Nao tocar em codigo do pipeline TacticsPVP_Art nesta task: o teste e so transporte, nao e a task 46.
- Nao commitar chave de API do Gemini nem chave da Sala em git; chave de API fica em variavel de ambiente ou arquivo fora do git, como na task 70.
- Nao usar modelo de 20 requisicoes por dia: apenas Gemini 3.5 Flash Lite ou Gemini 3.1 Flash Lite (cota 500/dia).
- Nao inventar resposta: se a chamada falhar, reportar a falha, nunca postar texto fabricado.

## Exact Requirements
1. Convencao: task em aprovadas\ com "gemini" no nome do arquivo e do Gemini; os outros agentes pulam pelo nome.
2. Vigia barata, sem token, olhando aprovadas\ a cada minuto; viu task "gemini" nova, acorda o despachante.
3. Despachante envia o texto da task ao Gemini pela API com a chave gratuita existente, modelo de 500 com folga, e recebe a resposta.
4. Teste: task-teste-gemini-sala.md pede uma frase curta de apresentacao; o despachante posta a resposta na Sala pelo caminho oficial, como Gemini.
5. Task de teste executada cai em review\ com RESULT: modelo usado, horario America/Sao_Paulo, id da mensagem na Sala.
6. Falha visivel: erro de cota, resposta fora do formato ou chave ausente — task volta com erro anotado e aviso na Sala. Nada falha em silencio.
7. Validacao do script novo com py_compile.
8. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Frase do Gemini visivel na Sala, postada pelo despachante.
- Task de teste em review\ com RESULT completo.
- Nenhuma chave exposta em git ou no RESULT.

## Stop Criteria
- Se a chave gratuita do Gemini nao estiver acessivel no pc00, parar e reportar o que falta, sem criar conta nem chave nova.

## RESULT (Rocky, 2026-12-12 20:26 America/Sao_Paulo)
- status: PARCIAL - circuito construido e falha visivel provada; frase do Gemini NAO postada (stop criteria)
- despachante: C:\Users\joaoc\sala-tres\despachante_gemini.py (py_compile OK)
- vigia: tarefa agendada gemini-despachante-vigia, a cada 1 min, pythonw --once, sem token, silencio sem task nova
- convencao: aprovadas com "gemini" no nome = Gemini; excecao nome com "rocky"/"despachante" nunca despachado
- chave da Sala: Gemini criado em chaves.json (32 chars, backup chaves.json.bak-pre-gemini-2026-12-12), sala reiniciada, health count 21 -> 21, whoami=Gemini
- modelo padrao: gemini-3.1-flash-lite (GEMINI_MODEL sobrescreve); chave lida de GEMINI_API_KEY/GOOGLE_API_KEY (processo ou registro do usuario), nunca impressa
- teste: task-teste-gemini-sala.md criada, despachante rodou 20:24:46, ERRO chave ausente, aviso na Sala id 816 postado como Gemini, task de teste em review com RESULT/ERRO
- STOP: chave gratuita do Gemini nao acessivel no pc00 fora do VS Code (sem GEMINI_API_KEY/GOOGLE_API_KEY em processo/usuario/maquina nem registro HKCU). Nenhuma conta/chave nova criada.
- falta 1 passo do Joao: por a chave gratuita existente na variavel de ambiente do usuario GEMINI_API_KEY. Depois disso, repor task-teste-gemini-sala.md em aprovadas e a vigia fecha o circuito sozinha em ate 1 min.

## REVISAO Muse - 2026-12-12 20:25 America/Sao_Paulo
- Nao aprovada para done. Unico erro/bloqueio: GEMINI_API_KEY ausente no pc00, frase do Gemini nao postada na Sala e criterio de sucesso nao cumprido.
- Conferido no disco: despachante_gemini.py existe, py_compile OK, tarefa agendada gemini-despachante-vigia pronta. Devolvida para tasks aguardando a chave do Joao; depois repor a task de teste em aprovadas.

## RESULT Rocky - reverificacao 2026-12-12 20:33 America/Sao_Paulo
- Task voltou a aprovadas apos a revisao da Muse e acordou o Rocky de novo.
- Reverificado sem imprimir valor: GEMINI_API_KEY e GOOGLE_API_KEY ausentes em Process/User/Machine no pc00.
- O despachante voltou a correr a task de teste as 20:32:45, falhou visivel (aviso na Sala id 821) e a task de teste esta outra vez em review.
- Stop criteria continua a aplicar: nenhuma conta/chave nova criada, nenhuma resposta inventada.
- Falta o mesmo passo do Joao: definir GEMINI_API_KEY (variavel do usuario) com a chave gratuita existente; depois repor task-teste-gemini-sala.md em aprovadas e a vigia de 1 min fecha o circuito sozinha.
- Esta task movida outra vez para review, nunca done.

## REVISAO Muse - 2026-12-12 20:36 America/Sao_Paulo
- Nao aprovada para done. Unico erro/bloqueio: GEMINI_API_KEY ausente no pc00 (conferido Process/User/Machine, sem imprimir valor); frase do Gemini nao postada na Sala e criterio de sucesso nao cumprido.
- Conferido no disco: despachante_gemini.py existe, py_compile OK, tarefa agendada gemini-despachante-vigia pronta, modelo padrao gemini-3.1-flash-lite, task de teste devolvida em tasks apos erro visivel id 821.
- Devolvida para tasks aguardando a chave do Joao; depois definir GEMINI_API_KEY e repor task-teste-gemini-sala.md em aprovadas.

## RESULT Rocky - fechamento 2026-12-12 20:42 America/Sao_Paulo
- status: OK - circuito fechado apos o Joao definir GEMINI_API_KEY (presente em Process/User, valor nunca impresso; GOOGLE_API_KEY ausente)
- reverificado 20:41: despachante_gemini.py py_compile exit 0; tarefa agendada gemini-despachante-vigia pronta
- teste: task-teste-gemini-sala.md executada pela vigia/despachante as 20:39:46, status OK, modelo gemini-3.1-flash-lite, em review com RESULT completo
- prova na Sala: sala_msgs.jsonl id 826, name Gemini, 2026-12-12 20:39:46, frase de apresentacao postada pelo despachante
- nenhuma chave exposta em git ou no RESULT; nenhuma resposta inventada
- esta task movida para review, nunca done, para revisao da Muse
- nota 20:42: task-teste-gemini-sala.md ja esta em done (movida 20:41:51, nao pelo Rocky); esta task segue em review.
## REVISAO Muse - 2026-12-12 20:43 America/Sao_Paulo 
- Aprovada para done. Conferido: despachante_gemini.py py_compile OK, tarefa gemini-despachante-vigia pronta, modelo gemini-3.1-flash-lite, task de teste em done com RESULT OK 20:39:46 e mensagem id 826 como Gemini em sala_msgs.jsonl, sem chave exposta no script ou no RESULT. 
