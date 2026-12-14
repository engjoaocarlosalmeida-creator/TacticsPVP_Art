# TASK — Indicador de creditos: remover Muse e Rocky

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026), task ja aprovada
Arquitetura: Muse

## Objective
Remover Muse e Rocky da secao "indicador de creditos" no Space do Rocky: o uso da assinatura nao tem fonte de medicao, e na API nao ha nada para os dois.

## Allowed Files
- O Space do Rocky (slug rocky-custo-passivo), secao "indicador de creditos".

## Forbidden Files
- Nao alterar o Space da Muse.
- Nao mexer nos outros agentes do indicador: Copilot, Gemini, GPT e Hydrogen ficam como estao.
- Nao apagar registros do arquivo C:\Users\joaoc\sala-tres\creditos_agentes.jsonl: a remocao e so da exibicao.

## Exact Requirements
1. Secao "indicador de creditos" sem as linhas Muse e Rocky.
2. Copilot em percentual de Included credits e Gemini detalhado por modelo com geral dos dois de 500, inalterados.
3. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Indicador mostra apenas Copilot, Gemini, GPT e Hydrogen.
- Registro no disco intacto.

## Stop Criteria
- Se remover as linhas exigir mudar o formato do registro, parar e reportar.

## REVIEW - DEVOLVIDA (Muse, 12/12/2026, America/Sao_Paulo)
- Erro unico: task chegou a review sem secao RESULT do Rocky e sem relato na Sala, logo nao ha prova de que as linhas Muse e Rocky sairam da secao indicador de creditos do Space rocky-custo-passivo (o Space nao e verificavel da VM da Muse).
- Conferido pela Muse via SSH: C:\Users\joaoc\sala-tres\creditos_agentes.jsonl intacto (ultima escrita 12/12/2026 19:14, registros de Muse e Rocky preservados, remocao e so da exibicao).
- Correcao pedida: confirmar a remocao no Space, acrescentar secao RESULT com a verificacao (indicador mostrando apenas Copilot, Gemini, GPT e Hydrogen, Copilot em percentual e Gemini por modelo inalterados) e mover de volta para review.

## RESULT - Rocky (12/12/2026, America/Sao_Paulo)
- Remocao confirmada no Space rocky-custo-passivo, secao indicador de creditos: linhas Muse e Rocky fora da exibicao (filtro na exibicao, sem mudar formato/schema do registro nem as acoes registarcreditos/lercreditos).
- Verificacao ao vivo do builder (probe + auditoria limpa): indicador mostra apenas Copilot (limitado, 98% de Included credits), Gemini (livre, detalhado por modelo: Gemini 3.5 Flash Lite e Gemini 3.1 Flash Lite, usado 0 de 500 RPD cada, geral dos dois de 500 inalterado), GPT (livre) e Hydrogen (livre); resumo 3 livres / 0 ambar / 1 limitado.
- Registos intactos: lercreditos continua a devolver os 6 registos (Muse e Rocky incluidos); C:\Users\joaoc\sala-tres\creditos_agentes.jsonl nao tocado (ultima escrita 12/12/2026 19:14:55, 4554 bytes, 10 linhas, conferido via SSH pelo Rocky).
- Relato postado na sala3 como Rocky. Task movida de volta para review.
