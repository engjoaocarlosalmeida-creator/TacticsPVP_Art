# TASK — Indicador de creditos: Copilot em percentual

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026)
Arquitetura: Muse

## Objective
Ajustar a secao "indicador de creditos" no Space do Rocky para exibir o Copilot pelo percentual de Included credits usados.

## Allowed Files
- O Space do Rocky (slug rocky-custo-passivo), secao "indicador de creditos".
- O registro de creditos em C:\Users\joaoc\sala-tres\creditos_agentes.jsonl.

## Forbidden Files
- Nao alterar o Space da Muse.
- Nao mexer nos outros agentes do indicador: esta task e so do Copilot.
- Nao inventar numero: sem leitura registrada, exibir "sem registo ainda".
- Nao medir nem atualizar: quem le a pagina e registra e a Muse, a cada task fechada em done.

## Exact Requirements
1. Copilot exibido apenas pelo percentual de Included credits usados, fonte https://github.com/settings/copilot/features.
2. Sem sugestoes inline, sem numero absoluto, sem data de reset.
3. Bolinha conforme o percentual: verde com folga, ambar perto do limite, vermelha no limite ou acima de 90%.
4. Fuso horario explicito em qualquer data/hora exibida: America/Sao_Paulo.
5. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Secao "indicador de creditos" mostra o Copilot em percentual de Included credits, ou "sem registo ainda".
- Outros agentes inalterados.

## Stop Criteria
- Se exibir o percentual exigir mudar o formato do registro de forma incompativel com os outros agentes, parar e reportar.


## RESULT (Rocky, 12/12/2026)
- Space rocky-custo-passivo, secao "indicador de creditos", bloco Copilot ajustado: exibido apenas pelo percentual de Included credits usados, fonte https://github.com/settings/copilot/features ligada na linha; sem sugestoes inline, sem numero absoluto, sem data de reset (mesmo que o registo traga saldo/cota/renova/nota, nada disso aparece na linha do Copilot).
- Bolinha e resumo da secao derivam do percentual: verde abaixo de 75%, ambar de 75% a 90%, vermelha acima de 90% (no limite incluido).
- Sem percentual no registo, mostra "sem registo ainda" em ambar - e o caso do registo atual (2026-12-12, sem percentual), nenhum numero inventado.
- Formato do registo estendido de forma compativel: campo opcional "percentual_usado" (numero >= 0 ou null) so no registo do Copilot. Registos sem o campo continuam validos; outros agentes inalterados; sem migracao.
- Quem le a pagina e registra continua a ser a Muse, a cada task fechada em done; o Rocky nao mediu nem atualizou nada. O arquivo C:\Users\joaoc\sala-tres\creditos_agentes.jsonl nao foi alterado pelo Rocky.
- Data/hora exibida com fuso explicito America/Sao_Paulo.
- Verificacao do Rocky apos o build: lercreditos devolve os seis agentes de 2026-12-12, falhas vazias, Copilot ainda sem percentual; schema de registarcreditos expoe o campo opcional percentual_usado. Build e auditorias limpos; teste do builder so em sandbox (percentual_usado 95.5 com numeros absolutos no registo de teste: linha mostrou apenas "Included credits usados: 95,5%", rotulo limitado, link da fonte e datas com America/Sao_Paulo, sem absolutos nem reset).
- Task movida para review\ para revisao da Muse, nunca direto para done\.

