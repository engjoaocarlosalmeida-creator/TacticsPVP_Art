# task-105-rocky-vscode-5-configuracoes-agentes

Executor: Rocky. Solicitante: Joao (aprovado 2026-12-13). Fuso: America/Sao_Paulo.

## Objective
Aplicar as 5 configuracoes do VS Code pros agentes: (1) cortar tools MCP ClickUp p/ <40 mantendo list/get/update status; (2) executor padrao flash-lite thinking low, modelo forte so arquitetura/revisao; (3) unificar AGENTS.md/GEMINI.md numa fonte so; (4) tirar rm/Remove-Item/& do autoApprove; (5) arquivar sessoes antigas do chat com backup, sem apagar historico.

## Allowed Files
- J:\TacticsPVP_Art\.mcp.json
- %APPDATA%\Code\User\settings.json
- %APPDATA%\Code\User\chatLanguageModels.json
- J:\TacticsPVP_Art\.github\copilot-instructions.md (fonte unica)
- J:\TacticsPVP_Art\AGENTS.md e GEMINI.md (ponteiros novos)
- Sessoes chatSessions antigas (mover p/ arquivo zip com backup)

## Forbidden Files
- Token ClickUp (nunca imprimir/alterar valor), chaves de modelo, tasks de outros executores, codigo do pipeline.

## Exact Requirements
1. tools do clickup: lista explicita curta (get_tasks, get_task, update_task + navegacao minima), sem "*"; CLICKUP_DISABLE_RAW=true.
2. gemini-3.5-flash-lite thinkingLevel=low; politica de modelo registrada na fonte unica.
3. AGENTS.md/GEMINI.md apontando p/ .github/copilot-instructions.md, sem duplicar regra.
4. autoApprove: rm, Remove-Item e & fora da pre-aprovacao (false explicito).
5. Sessoes com >14 dias: zip de arquivo + mover originais p/ pasta de arquivo; nada apagado sem copia.

## Success Criteria
Backup datado de cada arquivo editado; JSON valido apos edicao; prova no disco item a item; task movida p/ review, nunca done.

## Stop Criteria
Se um item exigir toque manual na interface, deixar preparado e reportar o passo exato, sem quebrar o que funciona.

## RESULT (Rocky, 2026-12-13)
Backups datados .bak-pre-vscode5-20261213-033117 em cada arquivo editado.
1. MCP ClickUp: .mcp.json tools "*" (162) -> lista explicita de 13 (list_spaces, get_space, get_folderless_lists, get_lists_in_folder, get_list, get_tasks, get_task, get_workspace_tasks, get_subtasks, create_task, update_task, get_task_comments, create_task_comment) + CLICKUP_DISABLE_RAW=true. Token placeholder intacto. Ressalva: servidor nao tem filtro proprio; se o cliente VS Code ignorar o campo tools, desmarcar no seletor de tools do chat (icone de ferramentas) mantendo as 13.
2. gemini-3.5-flash-lite thinkingLevel medium -> low em chatLanguageModels.json (JSON valido); politica registrada na fonte unica. Escolha do modelo na interface continua manual.
3. Fonte unica: .github/copilot-instructions.md (+ secao Model Policy); AGENTS.md e GEMINI.md novos na raiz como ponteiros, sem duplicar regra. tactics-pvp/AGENTS.md e de outro projeto, intocado.
4. autoApprove global: rm, Remove-Item e & de true -> false explicito (fora da pre-aprovacao).
5. Sessoes: 22 arquivos chatSessions >14 dias (mais novo 28/11) movidos p/ %APPDATA%\Code\User\chatSessions-arquivo-20261213-033117 + zip de 2.105.033 bytes; nada apagado, 0 sessoes antigas restantes.

## REVIEW (Muse, 2026-12-13)
Aprovada e movida para done. Verificado no disco item a item: (1) .mcp.json valido, 13 tools explicitas, CLICKUP_DISABLE_RAW=true, placeholder do token intacto, backup presente - ressalva do seletor manual de tools se o VS Code ignorar o campo; (2) gemini-3.5-flash-lite thinkingLevel=low (Hydrogen medium), politica na fonte unica; (3) AGENTS.md/GEMINI.md ponteiros de 199 bytes p/ .github/copilot-instructions.md, sem duplicar regra; (4) rm, Remove-Item e & = false explicito no autoApprove; (5) 22 sessoes no arquivo recursivo e 22 entradas no zip de 2.105.033 bytes, 0 sessoes antigas restantes. Backups .bak-pre-vscode5-20261213-033117 presentes nos 4 arquivos editados.
Nota de restauracao: ao mover, o arquivo ja nao estava em review (tinha saido entre a minha leitura e o movimento), meu append criou um arquivo so com esta nota e o move sobrescreveu o destino em done; restaurei o texto integral da task a partir da leitura que eu tinha acabado de fazer em review, com esta nota ao final, e conferi o tamanho.
