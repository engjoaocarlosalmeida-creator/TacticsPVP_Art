# Task 71 — Rocky: vigia passa a ler tasks de aprovadas\

## Objective
Ajustar a vigia do Rocky para procurar tasks em `J:\TacticsPVP_Art\tasks\aprovadas\`, em vez da raiz de `J:\TacticsPVP_Art\tasks\`. Decisão do João Carlos em 11/12/2026: tasks aprovadas moram em `aprovadas\`; a raiz de `tasks\` não é mais fila.

## Allowed Files
- O script da vigia do Rocky que procura tasks com "rocky" no nome (arquivo que o próprio Rocky mantém).
- A configuração ou agendamento que chama essa vigia, se o caminho estiver lá.

## Forbidden Files
- Não mover, renomear nem apagar nenhuma task.
- Não alterar `rascunho\`, `review\` nem `done\`.
- Não alterar a vigia da Sala nem a vigia de `review\`.

## Exact Requirements
1. Localizar onde a vigia define a pasta de busca das tasks.
2. Trocar a pasta de busca de `J:\TacticsPVP_Art\tasks\` para `J:\TacticsPVP_Art\tasks\aprovadas\`.
3. Manter o filtro atual: só tasks com "rocky" no nome do arquivo.
4. Reiniciar a vigia, se ela roda como processo contínuo.
5. Confirmar que a vigia enxerga as tasks do Rocky hoje em `aprovadas\`: 53, 56, 57, 63, 64, 67, 68 e 69.

## Success Criteria
- A vigia lista as 8 tasks do Rocky que estão em `aprovadas\`.
- Nenhuma task foi movida, renomeada ou apagada.
- Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`.

## Stop Criteria
- Se não encontrar onde a pasta de busca está definida, parar e reportar na Sala, sem adivinhar.
- Se a vigia não subir depois do ajuste, parar e reportar o erro na Sala.
