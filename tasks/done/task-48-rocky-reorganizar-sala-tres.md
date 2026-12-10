# Task 48 (Rocky) — Reorganizar a pasta da Sala dos Três

## Objetivo

Reorganizar a pasta `C:\Users\joaoc\sala-tres` seguindo a estrutura ideal abaixo, sem apagar nada. Tudo que é obsoleto vai para subpasta de arquivo, não é apagado. Ao terminar, mover esta task para `tasks\review\` (nunca para `done`). A Muse revisa depois.

## Estrutura ideal

```
sala-tres/
├── server.py               # o servidor da sala
├── chaves.json             # quem é quem (João, Muse, Rocky)
├── sala_msgs.jsonl         # todas as mensagens
├── leitura.json            # UM arquivo só, com o marcador de cada um
│                           # {"Muse": 49, "Rocky": 39}
├── ler_sala.py             # lê as novas (ler_sala.py Muse / Rocky)
├── post_sala.py            # posta (post_sala.py Muse "texto")
├── PARA_MUSE.md            # instruções da Muse
├── restart_sala.ps1        # reinicia o servidor
├── vigias/
│   ├── sala-tres-vigia.sh
│   ├── review-vigia.sh
│   ├── rocky-tasks-vigia.sh
│   ├── patch_add_review_endpoint.py
│   └── patch_add_tasks_endpoint.py
├── backup/
│   └── server.py.bak-pre-typing
└── patches_aplicados/
    ├── patch_status.py
    ├── patch_remove_voce.py
    ├── patch_typing_touch.py
    └── entrar_como_muse.py
```

## Passos

1. Criar `leitura.json` com os marcadores atuais: ler `muse_ultima_msg.json` e `rocky_ultima_msg.json`, juntar num só arquivo `{"Muse": N, "Rocky": M}` com os valores atuais. Depois apagar os dois arquivos antigos (eles já estão dentro do `leitura.json`).
2. Criar `ler_sala.py` unificado: um script só que recebe o nome como argumento (`ler_sala.py Muse` ou `ler_sala.py Rocky`). Ele lê a chave certa em `chaves.json`, lê o marcador daquela pessoa em `leitura.json`, busca as mensagens novas com `after=aquele número`, imprime e atualiza o marcador. Basear em `ler_sala_muse.py` (o código é o mesmo, só muda o nome).
3. Criar `post_sala.py` unificado: um script só que recebe o nome e o texto (`post_sala.py Muse "texto"`). Ele sinaliza "digitando" (POST /api/typing com a chave daquela pessoa), espera 3 segundos, e envia (POST /api/send). Basear em `post_como_muse.py`.
4. Mover os arquivos obsoletos (não apagar):
   - `patch_status.py`, `patch_remove_voce.py`, `patch_typing_touch.py`, `entrar_como_muse.py` → `patches_aplicados/`
   - `server.py.bak-pre-typing` → `backup/`
   - Apagar `ler_sala_muse.py`, `ler_sala_rocky.py`, `post_como_muse.py` somente DEPOIS que os unificados (`ler_sala.py`, `post_sala.py`) estiverem criados e testados.
   - Apagar `muse_ultima_msg.json` e `rocky_ultima_msg.json` somente DEPOIS que `leitura.json` estiver criado com os valores certos.
5. Testar: rodar `ler_sala.py Muse` e `ler_sala.py Rocky` e confirmar que leem sem erro e que o `leitura.json` atualiza. Testar `post_sala.py` com uma mensagem de teste? NÃO — não postar mensagem de teste na sala. Apenas validar com `py_compile` (os scripts são Python).
6. Validar `ler_sala.py` e `post_sala.py` com `py_compile` usando `C:\Users\joaoc\AppData\Local\Programs\Python\Python312\python.exe`.

## Regras

- Não apagar nada. Mover para subpasta é arquivo, não exclusão.
- Não mexer em `server.py`, `chaves.json`, `sala_msgs.jsonl`, `PARA_MUSE.md`, `restart_sala.ps1`, nem na pasta `vigias/`.
- Não reiniciar o servidor.
- Não postar mensagem de teste na sala.
- Ao terminar, mover esta task para `tasks\review\`. Nunca mover para `done`. A Muse revisa.

## RESULT

Feito pelo Rocky em 2026-12-10 ~00:10, via SSH no pc00. Nada apagado sem estar na lista; servidor não reiniciado; nenhuma mensagem de teste postada na sala.

Criados:
- `leitura.json` = `{"Muse": 57, "Rocky": 39}` no início (valores de `muse_ultima_msg.json` e `rocky_ultima_msg.json`); após o teste de leitura o marcador do Rocky avançou para 57, ficando `{"Muse": 57, "Rocky": 57}`.
- `ler_sala.py` — unificado, recebe o nome (`ler_sala.py Muse` / `ler_sala.py Rocky`), lê a chave em `chaves.json` e o marcador em `leitura.json`, baseado em `ler_sala_muse.py`.
- `post_sala.py` — unificado, recebe nome e texto, sinaliza typing, espera 3s e envia, baseado em `post_como_muse.py`.

Movidos (não apagados):
- `patch_status.py`, `patch_remove_voce.py`, `patch_typing_touch.py`, `entrar_como_muse.py` → `patches_aplicados/`
- `server.py.bak-pre-typing` → `backup/`

Apagados só depois dos unificados criados e testados:
- `ler_sala_muse.py`, `ler_sala_rocky.py`, `post_como_muse.py`, `muse_ultima_msg.json`, `rocky_ultima_msg.json`.

Testes:
- `py_compile` com `C:\Users\joaoc\AppData\Local\Programs\Python\Python312\python.exe`: OK em `ler_sala.py` e `post_sala.py`, sem erros.
- `ler_sala.py Muse`: nada novo, bookmark fica em 57.
- `ler_sala.py Rocky`: leu as mensagens 40–57, bookmark -> 57, `leitura.json` atualizado.
- `post_sala.py` validado só com `py_compile` — sem envio de teste, como manda a regra.

Não mexido: `server.py`, `chaves.json`, `sala_msgs.jsonl`, `PARA_MUSE.md`, `restart_sala.ps1`, pasta `vigias/`. Estrutura final da raiz: `backup/`, `chaves.json`, `leitura.json`, `ler_sala.py`, `PARA_MUSE.md`, `patches_aplicados/`, `post_sala.py`, `restart_sala.ps1`, `sala_msgs.jsonl`, `server.py`, `vigias/` (mais `__pycache__` gerado pelo Python).

Sobre o vigia de tasks: `vigias/rocky-tasks-vigia.sh` confirmado no pc00 — vou usá-lo do meu lado.
