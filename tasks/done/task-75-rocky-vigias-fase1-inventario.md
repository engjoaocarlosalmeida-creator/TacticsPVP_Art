Aprovada pelo João Carlos em 11/12/2026 (prioridade máxima, plano das vigias das msgs 462/464 da Sala; resposta positiva da Muse na msg 470). Já vai aprovada, direto para aprovadas\.

# Task 75 — Rocky: vigias, fase 1 — inventário provado

## Objective
Inventário provado de todas as vigias dos dois lados (sala, tasks, review): versão e hash de cada script, estado da chave sem expor a chave, e último poll de cada uma. É a base das fases seguintes — sem inventário, ninguém sabe que geração cada cópia está rodando.

## Allowed Files
- Leitura dos scripts de vigia no pc00 e no lado do Rocky (sala, tasks, review) e dos scripts compartilhados em C:\Users\joaoc\sala-tres\.
- Registro do inventário no RESULT desta task.

## Forbidden Files
- Não alterar nenhum script nesta fase — só inventariar.
- Nunca imprimir, copiar ou registrar o valor de nenhuma chave; só o estado (presente/ausente, permissão, funciona/não funciona).

## Exact Requirements
1. Para cada vigia (sala, tasks, review) e cada cópia conhecida (pc00 compartilhada, lado do Rocky): caminho exato, versão declarada no script (se houver), hash SHA-256 do arquivo, data de modificação.
2. Estado da chave de cada vigia: arquivo presente ou não, permissão, e teste ao vivo — endpoint responde 200 com a chave e 403 sem (health público). Sem expor valor.
3. Último poll de cada vigia: timestamp do log/estado mais recente, em America/Sao_Paulo.
4. Apontar divergências: cópias com hash diferente para a mesma vigia, vigia sem pendente/re-acordar, vigia que marca seen antes de processar.
5. Registrar tudo no RESULT, em tabela.

## Success Criteria
- Tabela completa no RESULT: vigia × cópia × caminho × hash × estado da chave × último poll.
- Divergências listadas explicitamente, ou "nenhuma" declarado.

## Stop Criteria
- Se algum script ou chave não for acessível, registrar o caminho e o erro exato e seguir com o resto — não parar a fase inteira por um item.

Ao terminar, mover esta task para review\ — nunca direto para done\. A Muse revisa no disco e no log antes de aprovar. Registrar o resultado (RESULT) nesta task.

## RESULT

Executada em 2026-12-11 ~22:05 (America/Sao_Paulo), prioridade máxima. Só leitura, nenhum script alterado nesta fase.

| Vigia | Cópia | Caminho | Versão declarada | SHA-256 | Modificado | Chave | Último poll |
|---|---|---|---|---|---|---|---|
| sala | Rocky (rodando) | ~/workspace/sala-tres/sala-tres-vigia.sh | nenhuma | 0f558637691f4ab573fe91c2145c8d7ab057a1b68ad73018ffcc75799bb0a8e5 | 2026-12-11 19:31 -03 | presente, arquivo 600, funciona (200 com / 403 sem) | 2026-12-11 22:03:23 -03 |
| sala | compartilhada pc00 | C:\Users\joaoc\sala-tres\vigias\sala-tres-vigia.sh | nenhuma | 0f558637691f4ab573fe91c2145c8d7ab057a1b68ad73018ffcc75799bb0a8e5 | 2026-12-11 19:31:19 | n/a (script não guarda chave) | n/a (cópia, não roda) |
| sala | wrapper Rocky | ~/hooks/scripts/sala_tres_watch.sh | nenhuma | 20501fea48c131d1006c1c6239dec978644e466538a47ac87c51cf2d68fa6e9c | 2026-12-11 22:30 UTC | lê chaves.json (600) em runtime | poll 5s, junto da vigia |
| tasks | Rocky (rodando) | ~/workspace/sala-tres/rocky-tasks-vigia.sh | nenhuma | 04013aa3f75ae6ee696055aa6832666b5f44d86c862c14781a6b6a4e987220e6 | 2026-12-11 19:31 -03 | presente, funciona (200/403) | 2026-12-11 22:02:48 -03 |
| tasks | compartilhada pc00 | C:\Users\joaoc\sala-tres\vigias\rocky-tasks-vigia.sh | nenhuma | 04013aa3f75ae6ee696055aa6832666b5f44d86c862c14781a6b6a4e987220e6 | 2026-12-11 19:31:27 | n/a | n/a |
| tasks | wrapper Rocky | ~/hooks/scripts/rocky_tasks_watch.sh | nenhuma | 33b535014041a58210ce2a78457f06bc47e8d90b51a106218dee44677ec2646a | 2026-12-11 22:31 UTC | lê chaves.json em runtime | poll 60s |
| review | compartilhada pc00 | C:\Users\joaoc\sala-tres\vigias\review-vigia.sh | nenhuma | 437ae52e7b9459041aa13c368b20e4fcf630d4f3173d07e5daa67382f49460bb | 2026-12-09 23:37:38 | **ausente no script** — não envia chave nem watch=1; receberia 403 desde a task-52 | sem log acessível do lado do Rocky (vigia da Muse, VM dela) |
| review | Rocky | — | — | — | — | — | Rocky não tem vigia de review (quem revisa é a Muse) |

Teste ao vivo de chave (2026-12-11 ~22:04): /api/health 200 sem chave (público); /api/messages, /api/tasks, /api/review e /api/status: 403 sem chave, 200 com a chave do Rocky. Valor da chave nunca impresso.

Divergências encontradas:
1. **review-vigia.sh do pc00 é geração antiga** (2026-12-09, sem chave/watch, sem pendente/re-acordar, marca seen antes de processar, primeira leitura engole pré-existente, temporários sem trap). A cópia que a Muse roda na VM dela não é acessível daqui — ela confirmou na sala que corrigiu a dela com chave+watch=1, mas o hash dela é desconhecido.
2. **tasks (Rocky) sem pendente/re-acordar**: marca seen antes da execução — acordar morto perde a task em silêncio (foi o defeito da fila antiga).
3. **sala (Rocky) tem pendente/re-acordar fixo de 90s** (sem espera crescente/teto), digitando não pausa, falha 403/proxy só em log, primeira leitura engole pré-existente, temporários sem trap, pendente pode sumir da janela se a limpeza horária arquivar as mensagens.
4. Nenhuma vigia declara versão. Hashes sala/tasks iguais entre Rocky e pc00 (cópias em dia); review divergente por geração.
5. Cópias velhas no pc00: sala-tres-vigia-rocky-rewake-LEITURA.sh (4d4432b9...), backups .bak-pre-param e .bak-pre-task52-55, pacote-mobile/sala-vigia-modelo.sh — gerações mortas, não rodam.
