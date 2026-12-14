# Task 72 — Rocky: tarefa agendada do Copilot passa a ler de aprovadas\

## Objective
Ajustar a tarefa agendada do Windows que acorda o Copilot para procurar tasks em `J:\TacticsPVP_Art\tasks\aprovadas\`, em vez da raiz de `J:\TacticsPVP_Art\tasks\`. Decisão do João Carlos em 11/12/2026: tasks aprovadas moram em `aprovadas\`; a raiz de `tasks\` não é mais fila.

## Allowed Files
- O script chamado pela tarefa agendada do Copilot no Windows.
- A definição da tarefa agendada, se o caminho estiver nela.

## Forbidden Files
- Não mover, renomear nem apagar nenhuma task.
- Não alterar `rascunho\`, `review\` nem `done\`.
- Não alterar o intervalo nem o horário da tarefa agendada.
- Não executar a task 60 do Copilot nesta task; só ajustar o caminho de busca.

## Exact Requirements
1. Localizar onde a tarefa agendada do Copilot define a pasta de busca das tasks.
2. Trocar a pasta de busca de `J:\TacticsPVP_Art\tasks\` para `J:\TacticsPVP_Art\tasks\aprovadas\`.
3. Manter o filtro atual: só tasks no padrão `task-<n>-copilot-<assunto>.md`.
4. Confirmar que a busca enxerga a task 60 do Copilot hoje em `aprovadas\`, sem executá-la.

## Success Criteria
- A busca da tarefa agendada encontra a task 60 em `aprovadas\`.
- Intervalo e horário da tarefa agendada inalterados.
- Nenhuma task foi movida, renomeada ou apagada.
- Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`.

## Stop Criteria
- Se não encontrar onde a pasta de busca está definida, parar e reportar na Sala, sem adivinhar.
- Se a tarefa agendada não puder ser lida ou alterada, parar e reportar o erro na Sala.
