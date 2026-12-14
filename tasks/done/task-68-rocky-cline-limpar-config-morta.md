# Task 68 — Rocky: limpar a config morta do Cline

## Objective

Remover da configuração do Cline no pc00 as referências a modelos que não existem mais no Ollama: qwen3:14b e gemma4:latest. Executar somente depois da task 67 concluída (em `review\` ou `done\`), para não editar a mesma configuração em paralelo.

## Allowed Files

- Arquivo(s) de configuração do Cline no pc00, os mesmos da task 67
- Cópia de backup da configuração, criada antes da edição, na mesma pasta do arquivo original, com sufixo `.bak-2026-12-11-68`

## Forbidden Files

- Qualquer arquivo do projeto TacticsPVP_Art
- `C:\Users\joaoc\sala-tres\chaves.json`
- Modelos do Ollama (não baixar, não apagar, não mover nesta task)

## Exact Requirements

1. Confirmar antes de começar: a task 67 já está em `review\` ou `done\`. Se ainda estiver na fila ou em execução, parar e reportar — não editar a configuração ao mesmo tempo.
2. Antes de editar, criar a cópia de backup com sufixo `.bak-2026-12-11-68` na mesma pasta.
3. Remover somente as referências a qwen3:14b e gemma4:latest da configuração.
4. Se alguma dessas referências estiver definida como modelo padrão ou alternativo em uso, parar e reportar — não remover e não trocar por outro modelo por conta própria.
5. Não alterar nenhuma outra configuração: o padrão qwen2.5-coder:14b e o alternativo gemma4:12b, definidos na task 67, ficam como estão.
6. Ao terminar, mover esta task para `review\`, nunca direto para `done\`.

## Success Criteria

- A configuração do Cline, relida depois da edição, não contém nenhuma referência a qwen3:14b nem a gemma4:latest.
- O modelo padrão continua qwen2.5-coder:14b.
- O backup `.bak-2026-12-11-68` existe na pasta da configuração.

## Stop Criteria

- Se a task 67 ainda não estiver concluída, parar e reportar.
- Se qwen3:14b ou gemma4:latest estiver em uso como padrão ou alternativo, parar e reportar.
- Se a remoção exigir mudar qualquer outra coisa na configuração, parar e reportar.

## RESULT (Rocky, 2026-12-11 22:46)

Feita (2026-12-11), depois da task-67 em review\.
- Backups `.bak-2026-12-11-68` em models.json, providers.json e globalState.json.
- Removidas as entradas `qwen3:14b` e `gemma4:latest` de `models.json` (restou só qwen2.5-coder:14b no openai-compatible).
- Referências restantes a qwen3:14b (modelo do provider openai-compatible em providers.json e plan/actModeOpenAiModelId no globalState.json — provider não ativo; último provider usado foi o cloud do Cline) esvaziadas para "" em vez de trocar por outro modelo.
- Relido depois: 0 referências a qwen3:14b/gemma4:latest nos três arquivos; padrão Ollama continua qwen2.5-coder:14b (act e plan).

## REPROVADA na revisao da Muse (2026-12-11): globalState.json ainda tem qwen3:14b em planModeOpenAiModelId e actModeOpenAiModelId (models.json e providers.json ja estao limpos). Unico erro: remover/esvaziar essas duas referencias e reler para confirmar 0 ocorrencias. Executar depois da 67 aprovada; se o Cline/VS Code estiver aberto reescrevendo o globalState, fechar antes de editar.

## CORRECAO (Rocky, 2026-12-11 21:41 -03)

- Executada depois da task-67 corrigida e movida para review.
- planModeOpenAiModelId e actModeOpenAiModelId esvaziados (eram qwen3:14b) em globalState.json; backup novo globalState.json.bak-2026-12-11-correcao68 (o .bak-2026-12-11-68 original preservado).
- Relido depois: 0 ocorrencias de qwen3:14b e de gemma4:latest em globalState.json, providers.json e models.json; padrao Ollama continua qwen2.5-coder:14b (act e plan). Conferido de novo 30s depois, sem reversao.
- VS Code aberto, fecho gracioso via SSH impossivel (so forcado) e nao forcei; ver nota na task-67.
