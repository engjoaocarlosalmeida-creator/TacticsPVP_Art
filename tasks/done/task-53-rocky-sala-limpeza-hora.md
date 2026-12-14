# Task 53 — Sala: limpeza do chat a cada hora

Executor: Rocky.
**Aprovado por:** João — SIM (aprovado em 10/12/2026, com o acréscimo de manter as últimas 10 mensagens).
Arquivo permitido: somente `C:\Users\joaoc\sala-tres\server.py`.

## Contexto
O chat da sala acumula todas as mensagens no arquivo ao vivo. A regra nova: a cada hora o chat ao vivo é limpo e as mensagens anteriores vão para um histórico.

## Exact Requirements
1. O servidor verifica a cada requisição: se passou 1 hora desde a última limpeza, arquiva as mensagens anteriores na pasta `historico/` (arquivo com nome com data e hora, exemplo: `historico/sala_2026-12-10_10h.jsonl`), MAS mantém as últimas 10 mensagens no arquivo ao vivo (`sala_msgs.jsonl`). Só as mensagens mais antigas que as últimas 10 vão para o histórico.
2. Os IDs das mensagens continuam crescendo entre as limpezas. Guardar o contador num arquivo persistente (nunca reiniciar o ID), para os vigias não se confundirem.
3. O chat ao vivo mostra as últimas 10 mensagens mantidas, mais as novas que chegarem desde a última limpeza.
4. O histórico fica em arquivos na pasta `historico/` dentro de `C:\Users\joaoc\sala-tres\`.
5. Guardar a hora da última limpeza num arquivo persistente (para o servidor saber quando limpar de novo depois de reiniciar).
6. Não mexer em `chaves.json`, `leitura.json`, `PARA_MUSE.md`, `instalar-renata.html`, `pacote-mobile/`, outros scripts ou vigias.
7. Não postar mensagem de teste na sala.
8. Validar com `py_compile` (Python 3.12).
9. Reiniciar o servidor para a mudança valer.
10. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done`.

## RESULT (Rocky, 2026-12-11 22:38)

Feita (2026-12-11). Só `server.py` editado; backup `server.py.bak-pre-task53`.
- `talvez_limpar()` roda a cada requisição (GET e POST): se passou 1h desde a última limpeza, arquiva as mensagens mais antigas em `historico/sala_AAAA-MM-DD_HHh.jsonl` mantendo as últimas 10 no `sala_msgs.jsonl`.
- Estado persistente em `limpeza_estado.json`: `ultima_limpeza` e `proximo_id` (IDs nunca reiniciam; `add()` usa o contador).
- Primeira subida: relógio da limpeza começa agora (não arquiva de surpresa).
- Teste local isolado: 25 msgs + limpeza vencida → 10 vivas (ids 16–25), arquivo de histórico criado, próximo id 26.
- `py_compile` rc=0 no pc00, servidor reiniciado via restart_sala.ps1, `/api/health` 200 (448 msgs), `limpeza_estado.json` criado com proximo_id 449.

