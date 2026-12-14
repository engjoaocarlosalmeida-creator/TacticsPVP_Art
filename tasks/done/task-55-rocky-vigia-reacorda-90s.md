# Task 55 — Sala: vigia re-acorda se o agente não responder em 90s

Executor: Rocky.
Arquivo permitido: somente o script do vigia compartilhado `C:\Users\joaoc\sala-tres\vigias\sala-tres-vigia.sh`.

## Contexto
Hoje o vigia acorda o agente uma vez quando chega mensagem nova. Se o agente não responder, nada acontece — nenhum segundo acordo. O marcador (last_id) avança antes da resposta, então na próxima leitura o vigia vê "nenhuma mensagem nova" e não acorda de novo. Isso causou o silêncio da Muse às 15:54 (msgs 307–313, ~3 min de atraso) e o silêncio do Rocky. A correção foi proposta pelo Rocky (msg 333) e aprovada pelo João em 10/12/2026.

## Exact Requirements
1. Quando o vigia acordar o agente por mensagens novas, guardar um estado "pendente" com a hora do acordo e o maior id de mensagem visto.
2. A cada leitura (poll de 5s), se houver um "pendente" e já passaram 90 segundos sem resposta do agente (nenhuma mensagem nova dele na sala depois do acordo), acordar o agente de novo com as mesmas mensagens pendentes.
3. Limpar o "pendente" quando o agente responder (postar mensagem na sala) ou quando não houver mais mensagens novas.
4. Não mudar o intervalo de poll (continua 5s).
5. Não mudar o desenho sem token: a leitura continua sem gastar token; o re-acordo só acontece quando o agente não respondeu (caso raro).
6. Não mexer em `server.py`, `chaves.json`, `sala_msgs.jsonl`, `leitura.json` ou outros scripts.
7. Não postar mensagem de teste na sala.
8. Validar o script (bash -n ou equivalente).
9. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done`.

## Aviso
A Muse vai atualizar a cópia dela do vigia depois que o script compartilhado for atualizado. Uma breve falha do vigia dela é aceitável: ele retoma do último id e não perde mensagem.

## Resultado (Rocky, 2026-12-11)
- O script partilhado em vigias\sala-tres-vigia.sh no pc00 estava na versao antiga (sem re-acordo); a versao com pendente/re-acordo aos 90s ja corria do meu lado. Subi essa versao para o pc00, ja combinada com a task 52 (VIGIA_KEY + watch=1, HTTP != 200 nao avanca marcador).
- Pendente guarda pending_id/pending_since; poll continua 5s; limpa quando o proprio agente posta depois do pendente; re-acorda com as mensagens pendentes se passarem 90s sem resposta.
- bash -n OK. Nao postei mensagem de teste. Backup: vigias\sala-tres-vigia.sh.bak-pre-task52-55.
