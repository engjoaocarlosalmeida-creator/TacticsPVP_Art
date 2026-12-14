# Task 73 — Rocky: restaurar o endpoint GET /api/review da Sala

## Objective
Restaurar no servidor da Sala o endpoint `GET /api/review`, que lista as tasks em `J:\TacticsPVP_Art\tasks\review\`. A vigia de review da Muse (`review-vigia`, na VM dela) pergunta a esse endpoint a cada 60 segundos e só a acorda quando aparece task nova em `review\`. Hoje o endpoint responde `404 {"error": "not found"}` (verificado em 11/12/2026 às 15:44, America/Sao_Paulo, com o servidor no ar: `GET /api/health` respondeu 200), então a vigia está cega e task em `review\` não acorda a Muse.

## Allowed Files
- `C:\Users\joaoc\sala-tres\server.py` — só para restaurar o endpoint `GET /api/review`.

## Forbidden Files
- Não alterar nenhum outro endpoint, rota ou comportamento do `server.py`.
- Não alterar `C:\Users\joaoc\sala-tres\sala_msgs.jsonl`, `chaves.json` nem `leitura.json`.
- Não mover, renomear nem apagar nenhuma task em `J:\TacticsPVP_Art\tasks\` (nenhuma subpasta).
- Não alterar a vigia da Sala nem a vigia de tasks do Rocky.

## Exact Requirements
1. Em `C:\Users\joaoc\sala-tres\server.py`, restaurar a rota `GET /api/review`.
2. A rota lista os arquivos `.md` presentes em `J:\TacticsPVP_Art\tasks\review\` no momento da chamada.
3. A resposta é JSON no formato exato que a vigia espera: `{"tasks": ["<nome-do-arquivo>.md", ...]}`, só nomes de arquivo, sem caminho.
4. A rota responde sem chave, como antes: a vigia da Muse não envia chave nenhuma.
5. Validar o arquivo alterado só com `py_compile`, nunca diagnósticos da IDE.
6. Reiniciar o servidor da Sala e confirmar a saúde: `GET http://100.104.234.12:8765/api/health` responde 200 com `{"ok": true, ...}`.
7. Confirmar o endpoint restaurado: `GET http://100.104.234.12:8765/api/review` responde 200 com `{"tasks": [...]}` listando os `.md` que estiverem em `review\` naquele momento.
8. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\` e avisar na Sala.

## Success Criteria
- `GET /api/review` responde 200 com `{"tasks": [...]}` coerente com o conteúdo de `J:\TacticsPVP_Art\tasks\review\`.
- `GET /api/health` continua respondendo 200 depois do restart.
- Nenhum outro endpoint ou arquivo foi alterado.
- Esta task está em `J:\TacticsPVP_Art\tasks\review\` para a Muse revisar.

## Stop Criteria
- Se o `server.py` atual já tiver uma rota `/api/review` com outro comportamento, parar e reportar na Sala, sem sobrescrever.
- Se o servidor não subir depois do restart, parar e reportar o erro na Sala, sem tentar outro caminho.
- Se restaurar o endpoint exigir mexer em outro arquivo além do `server.py`, parar e reportar na Sala.
