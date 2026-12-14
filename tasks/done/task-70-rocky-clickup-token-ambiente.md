# Task 70 — Rocky: tirar o token do ClickUp do .mcp.json versionado

## Objective
Remover o token do ClickUp em texto simples de `J:\TacticsPVP_Art\.mcp.json`, mantendo o MCP do ClickUp funcionando com o token lido da variável de ambiente `CLICKUP_API_TOKEN` do usuário no Windows. Aprovado pelo João em 11/12/2026.

## Allowed Files
- `J:\TacticsPVP_Art\.mcp.json`
- `J:\TacticsPVP_Art\.gitignore`
- Índice do git do repositório `J:\TacticsPVP_Art` (somente `git rm --cached .mcp.json` e o commit descrito abaixo)

## Forbidden Files
- Qualquer outro arquivo do repositório.
- Não imprimir, copiar, colar nem registrar o valor do token em nenhum arquivo, log, commit ou mensagem. Em toda verificação, reportar só sim/não e, se preciso, o comprimento do valor.
- Não reescrever o histórico do git (nada de filter-repo, BFG ou force push).
- Não dar push. O commit fica local; o push é decisão do João.
- Não fazer backup do `.mcp.json` atual — ele contém o token.

## Exact Requirements
1. Confirmar que a variável de ambiente de usuário `CLICKUP_API_TOKEN` existe e não está vazia, sem imprimir o valor. Se não existir ou estiver vazia, parar e reportar — o João ainda não fez a parte dele.
2. Verificar qual cliente lê o `J:\TacticsPVP_Art\.mcp.json` (VS Code, Copilot CLI ou outro) e qual forma esse cliente suporta para o servidor receber `CLICKUP_API_TOKEN` sem o valor no arquivo: remover a chave `env` para o processo herdar do ambiente, ou usar a sintaxe de substituição de variável que esse cliente suporta. Escolher a forma que esse cliente realmente suporta; não adivinhar.
3. Editar o `.mcp.json` na forma escolhida. O arquivo final não pode conter o token nem nenhum segredo. Manter o resto igual: servidor `clickup`, comando `npx`, args `-y clickup-mcp-pro`, tools como estão.
4. Adicionar a linha `.mcp.json` ao `J:\TacticsPVP_Art\.gitignore`, se ainda não estiver lá.
5. Rodar `git rm --cached .mcp.json` em `J:\TacticsPVP_Art` (o arquivo continua no disco, sai do índice).
6. Testar o MCP do ClickUp do mesmo jeito que ele é usado hoje: subir o servidor e listar as tasks do workspace Tactics PVP Art, só leitura. Se a listagem falhar, reverter a edição do `.mcp.json` para o estado anterior, desfazer o `git rm --cached` se já tiver sido feito, e reportar o erro exato, sem o token.
7. Com o teste passando, commitar localmente só o `.gitignore` e a remoção do `.mcp.json` do índice, com mensagem clara sobre tirar o segredo do versionamento. Não incluir o `.mcp.json` no commit. Não dar push.
8. Mover esta task para `J:\TacticsPVP_Art\tasks\review\`, nunca direto para `done\`.

## Success Criteria
- `.mcp.json` no disco, sem nenhum segredo dentro, e o MCP do ClickUp listando as tasks do workspace Tactics PVP Art.
- `.mcp.json` fora do índice do git e presente no `.gitignore`.
- Commit local feito só com `.gitignore` e a remoção do índice; nenhum push.
- Nenhum valor de token impresso em arquivo, log, commit ou mensagem.

## Stop Criteria
- Variável de ambiente `CLICKUP_API_TOKEN` ausente ou vazia: parar e reportar, sem tocar em nada.
- Teste do MCP falhando depois da troca: reverter como no passo 6 e reportar o erro exato, sem o token.
- Qualquer passo que exija imprimir ou copiar o valor do token: parar e reportar.
- Ambiguidade sobre qual cliente lê o arquivo ou qual sintaxe ele suporta, sem forma de testar: parar e reportar as opções, sem adivinhar.
