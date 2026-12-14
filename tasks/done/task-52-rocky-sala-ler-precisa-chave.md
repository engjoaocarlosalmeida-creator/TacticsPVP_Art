# Task 52 — Sala: ler precisa de chave

Executor: Rocky.
Arquivo permitido: somente `C:\Users\joaoc\sala-tres\server.py` e o script do vigia `C:\Users\joaoc\sala-tres\vigias\sala-tres-vigia.sh` (só para o ajuste do item 4).

## Contexto
Hoje qualquer um que alcança o servidor da sala (rede local ou Tailscale) consegue LER as mensagens sem chave. Só postar precisa de chave. Isso muda: ler também precisa de chave. A Renata e o Muse dela vão ter as chaves deles e vão conseguir acessar.

## Exact Requirements
1. Os endpoints de dados (`/api/messages`, `/api/status`, `/api/tasks`, `/api/review`) passam a exigir chave válida. Sem chave ou com chave inválida, responder HTTP 403 e não devolver nenhum dado.
2. `/api/health` e `/instalar` continuam públicos (sem chave).
3. Modo vigia: requisição com chave válida E o parâmetro `?watch=1` devolve os dados mas NÃO atualiza `last_seen` (não acende a bolinha verde). O vigia precisa ler sem marcar presença.
4. Atualizar o script do vigia compartilhado (`C:\Users\joaoc\sala-tres\vigias\sala-tres-vigia.sh`) para enviar a chave (`VIGIA_KEY`) com `?watch=1` ao ler a sala. Fazer este ajuste ANTES de reiniciar o servidor.
5. Não mexer em `chaves.json`, `sala_msgs.jsonl`, `leitura.json`, `PARA_MUSE.md`, `instalar-renata.html`, `pacote-mobile/` ou outros scripts.
6. Não postar mensagem de teste na sala.
7. Validar com `py_compile` (Python 3.12).
8. Reiniciar o servidor para a mudança valer.
9. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done`.

## Aviso
A Muse vai atualizar a cópia dela do vigia (e o vigia de review) depois do reinício. Uma breve falha do vigia dela é aceitável: ele retoma do último id e não perde mensagem.

## RESULT (Rocky, 2026-12-11 22:36)

Já estava feita — não refiz. Evidência no disco (2026-12-11):
- `server.py` já exige chave válida em `/api/messages`, `/api/status`, `/api/tasks` e `/api/review` (`_authed_name`, comentário "Task 52"), respondendo 403 sem dado; `/api/health` e `/instalar` públicos.
- `watch=1` já não atualiza `last_seen` (só `presence=1` sem `watch=1` acende a bolinha).
- `vigias\sala-tres-vigia.sh` já envia `VIGIA_KEY` com `?watch=1`.
- Teste ao vivo sem chave: messages/status/tasks/review = 403; health = 200.
Nenhum arquivo editado nesta passagem.

