# TASK_OS_18 - VS Code autoApprove estreito (rodada 2 item 6)

## Objective
Estreitar chat.tools.terminal.autoApprove nos settings do VS Code do pc00: escrita generica e push/reset voltam a pedir clique; git fluido so leitura+add+commit enumerado.

## Allowed Files
- C:\Users\joaoc\AppData\Roaming\Code\User\settings.json
- C:\Users\joaoc\sala-tres\SUGESTOES.md (nota de execucao)

## Forbidden Files
- Qualquer outro settings, chave ou segredo.

## Exact Requirements
- false explicito: Copy-Item, Add-Content, New-Item, Set-Content, Move-Item, git push, git reset (generico e com -C no repo).
- Remover a entrada ampla git -C 'J:\TacticsPVP_Art' = true.
- Git fluido enumerado no repo: status, diff, log, show, add, commit = true.
- rm, Remove-Item e & seguem false.
- Residuo consciente registrado, sem alterar: chat.editing.autoAcceptDelay=10 e python do venv aprovado.
- Backup datado dos settings antes; prova lendo de volta o JSON editado.

## Success Criteria
- JSON valido na releitura, valores acima conferidos um a um, entrada ampla ausente.

## Stop Criteria
- Settings ilegivel ou JSON invalido: parar sem gravar.

## RESULT (Rocky, 2026-12-14, America/Sao_Paulo)
- Segunda aprovacao do Joao 12:35 no chat principal, com ajustes da critica da Muse.
- Backup: settings.json.bak-pre-os18-20261214-123618
- Prova na releitura: Copy/Add/New/Set/Move-Item = false; git push/reset generico e com -C = false; git -C repo status/add/commit = true (diff/log/show tambem enumerados); entrada ampla ausente; rm/Remove-Item/& = false; JSON valido.
- Residuo consciente: autoAcceptDelay=10 e python do venv = true, mantidos e registrados.
- Estado: review para a Muse.
