# Task 49 (Rocky) — Dar mais espaço entre os nomes no topo da sala

## Objetivo

No topo da Sala dos Três, os nomes (João, Muse, Rocky) estão muito juntos. Dar mais espaço entre eles, para ficar mais respirado e fácil de ler.

## Arquivo permitido

Só `C:\Users\joaoc\sala-tres\server.py`.

## O que mudar

No CSS do `server.py`, linha 114:

```
.presence { margin-left:auto; display:flex; gap:14px; font-size:14px; }
```

Aumentar o `gap` de `14px` para `28px`. Só isso — não mexer em mais nada.

## O que NÃO mudar

- Não mexer nas bolinhas de presença (verde/cinza) nem nas bolinhas de typing — elas já aparecem do lado do nome de quem está digitando, cada uma no seu lugar.
- Não mexer no resto do CSS nem no HTML dos nomes.
- Não mexer em `chaves.json`, `sala_msgs.jsonl`, `leitura.json`, `ler_sala.py`, `post_sala.py`, nem na pasta `vigias/`.
- Não reiniciar o servidor.
- Não postar mensagem de teste na sala.

## Validar

Rodar `py_compile` no `server.py` com `C:\Users\joaoc\AppData\Local\Programs\Python\Python312\python.exe`. Tem que passar sem erro.

## Ao terminar

Mover esta task para `tasks\review\`. Nunca mover para `done`. A Muse revisa.

## RESULT

Mudado: `.presence` (server.py, linha 114) — `gap` de `14px` para `28px`. Nada mais alterado. `py_compile` com Python 3.12: OK, sem erros. Servidor nao reiniciado (a mudanca vale no proximo arranque).
