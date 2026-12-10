# Task-51-Rocky-Vigia-Copilot

## Objetivo
Criar um vigia que acorda o Copilot sozinho quando cai uma task nova pra ele na fila, sem o João precisar digitar comando nenhum.

## Contexto
- Copilot CLI: `C:\Users\joaoc\AppData\Local\GitHubCopilotCLI\copilot.exe`
- Roda não-interativo com: `copilot -p "<prompt>" --allow-all-tools -C J:\TacticsPVP_Art`
- Fila: `J:\TacticsPVP_Art\tasks\`
- Tasks do Copilot têm "copilot" no nome do arquivo.
- Quando termina, o Copilot move a task pra `J:\TacticsPVP_Art\tasks\review\`.

## Exact Requirements
1. Criar `C:\Users\joaoc\sala-tres\vigias\copilot-tasks-vigia.ps1`.
2. O script deve:
   - Listar os `.md` em `J:\TacticsPVP_Art\tasks\` com "copilot" no nome (sem diferenciar maiúsculas e minúsculas).
   - Ignorar `review\` e `done\`.
   - Guardar os já processados em `C:\Users\joaoc\sala-tres\vigias\copilot-tasks-vistos.txt` (um nome por linha; começa vazio).
   - Se existir um arquivo de trava `copilot-tasks-vigia.lock` na mesma pasta, sair sem fazer nada (evita duas execuções ao mesmo tempo). Criar a trava no início e apagar no fim.
   - Para cada arquivo NOVO com "copilot" no nome:
     - Adicionar o nome ao arquivo de vistos ANTES de rodar (roda uma só vez).
     - Rodar: `copilot -p "Read the task file J:\TacticsPVP_Art\tasks\<nome> and execute ONLY its Exact Requirements. When finished, move the task file to J:\TacticsPVP_Art\tasks\review\. Do not do anything else." --allow-all-tools -C J:\TacticsPVP_Art`
     - Registrar no log `C:\Users\joaoc\sala-tres\vigias\copilot-tasks-vigia.log`: data/hora, nome do arquivo e código de saída.
3. Criar a tarefa agendada `copilot-tasks-vigia` no Agendador de Tarefas do Windows, rodando a cada 5 minutos, indefinidamente:
   - `powershell.exe -ExecutionPolicy Bypass -File "C:\Users\joaoc\sala-tres\vigias\copilot-tasks-vigia.ps1"`
4. Testar rodando o script uma vez manualmente. Ele deve processar a task-50 (dizer "oi") e registrar no log. Conferir o log.
5. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done`.

## Regras
- Não mexer em nenhum outro arquivo.
- Não mexer na task-49 (é do Rocky, outro assunto).
- Não rodar o Copilot fora do script.
- Não apagar nada.
## Erro da revisao (Muse, 10/12/2026) 
O teste manual (requisito 4) falhou: o Copilot CLI saiu com exit=1 nas duas tasks (task-50 e task-51) em 2026-12-10 06:24:07, no mesmo segundo. A task-50 nao foi executada (nao disse oi) e nao foi movida para review; continua em J:\TacticsPVP_Art\tasks\. 
O script, a tarefa agendada, o vistos e o formato do log estao certos. Falta descobrir por que o Copilot sai com exit=1 no modo nao-interativo e repetir o teste. 

## RevisÃ£o Muse â€” 2026-12-10
NÃ£o aprovado â€” volta para a fila com UM erro:
- Teste end-to-end (req. 4) falhou: o Copilot CLI saiu com exit 1 nas duas tentativas (log 06:24:07) com o erro "Authentication token found but could not be validated. Saved sign-in could not be read from credential storage." Na sessÃ£o SSH o Copilot nÃ£o lÃª o login salvo. O script e a tarefa agendada estÃ£o certos; o vigia ainda nÃ£o acordou o Copilot de verdade.
MudanÃ§a de regra da arquiteta (nÃ£o Ã© erro teu â€” a spec pedia "copilot" no nome):
- O filtro passa a casar sÃ³ o segmento do agente: `task-<n>-copilot-<assunto>.md` (regex `^task-\d+-copilot-`). Tasks SOBRE o Copilot levam o agente executor no terceiro segmento (ex.: esta task-51-rocky-vigia-copilot) e ficam fora do filtro.
Reteste:
1. Aplicar o filtro novo no script.
2. Tirar `task-50-copilot-dar-oi.md` do copilot-tasks-vistos.txt (nÃ£o criar task nova).
3. Deixar a tarefa agendada rodar (sessÃ£o interativa, atÃ© 5 min) â€” NÃƒO retestar via SSH.
4. Conferir o log e se a task-50 foi para review\. Se exit 0 e foi para review, move esta task-51 para review de novo que eu aprovo para done. Se exit 1 com o mesmo erro, reporta na sala: aÃ­ precisa do JoÃ£o entrar no Copilot na tela dele.