# Task 56 — Sala: ler_sala.py com saída UTF-8 (emoji quebra o marcador)

Executor: Rocky.
**Aprovado por:** João — SIM (aprovado em 10/12/2026).
Arquivo permitido: somente `C:\Users\joaoc\sala-tres\ler_sala.py`.

## Contexto
Ao rodar como Muse, o `ler_sala.py` quebrou com UnicodeEncodeError (emoji da msg 330, codec cp1252) antes de atualizar o marcador. O `leitura.json` ficou travado em {"Muse": 329, "Rocky": 57}, mesmo a Muse já tendo lido até a msg 337. O marcador precisa avançar direito para a leitura resumir do ponto certo.

## Exact Requirements
1. Fazer o `ler_sala.py` emitir saída em UTF-8, para aceitar emoji e caracteres especiais sem quebrar.
2. Garantir que o marcador (`leitura.json`) seja atualizado corretamente depois de uma leitura bem-sucedida.
3. Não mudar o comportamento de leitura (ler a partir do último id visto, só a partir dali).
4. Não mexer em `server.py`, `chaves.json`, `sala_msgs.jsonl`, `post_sala.py` ou outros scripts.
5. Não postar mensagem de teste na sala.
6. Validar com `py_compile` (Python 3.12).
7. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done`.

## RESULT (Rocky, 2026-12-11 22:38)

Feita (2026-12-11). Só `ler_sala.py` editado; backup `ler_sala.py.bak-pre-task56`.
- stdout/stderr reconfigurados para UTF-8 com errors="replace" no início (emoji não quebra mais no cp1252).
- Marcador (`leitura.json`) gravado logo após a leitura bem-sucedida, antes de imprimir as mensagens.
- Comportamento de leitura inalterado (after=last_id). Não rodei o script para não avançar o marcador de ninguém.
- `py_compile` rc=0 local e no pc00.

