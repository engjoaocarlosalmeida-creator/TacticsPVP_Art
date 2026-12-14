# TASK — Correcao do indicador de creditos: grupo Gemini

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026)
Arquitetura: Muse

## Objective
Corrigir a secao "indicador de creditos" no Space do Rocky para o grupo Gemini: medir apenas RPD, detalhado por modelo e depois geral, com o geral baseado nos dois modelos de 500 requisicoes por dia.

## Allowed Files
- O Space do Rocky (slug rocky-custo-passivo), secao "indicador de creditos".
- O registro de creditos em C:\Users\joaoc\sala-tres\creditos_agentes.jsonl.

## Forbidden Files
- Nao alterar o Space da Muse.
- Nao mexer nos outros agentes do indicador: esta correcao e so para o grupo Gemini.
- Nao inventar numero: leitura que falha registra a falha, nao zero.
- Nao pedir reporte ao Gemini.

## Exact Requirements
1. Grupo Gemini: medir apenas RPD (requisicoes por dia, teto real de uso do dia), fonte pagina do AI Studio rate-limit, intervalo de 1 dia.
2. Mesmos modelos da lista, sempre: detalhado por modelo, depois o geral.
3. O geral e baseado apenas nos dois modelos com cota de 500 requisicoes por dia: Gemini 3.5 Flash Lite e Gemini 3.1 Flash Lite. Nao somar RPD de cotas separadas.
4. Preferencia de envio para os dois modelos de 500; os de 20 requisicoes por dia sao especiais, so em casos especificos. Registrar essa preferencia na secao.
5. Por enquanto so a Muse atualiza o indicador; o Rocky nao atualiza nem mede. A secao apenas exibe o que estiver no registro.
6. Fuso horario explicito em qualquer data/hora exibida: America/Sao_Paulo.
7. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Secao "indicador de creditos" mostra o grupo Gemini detalhado por modelo (RPD) e o geral dos dois modelos de 500.
- Outros agentes inalterados.
- Nenhum numero inventado.

## Stop Criteria
- Se exibir o detalhado exigir mudar o formato do registro de forma incompativel com os outros agentes, parar e reportar.


## RESULT (Rocky, 12/12/2026)
- Space rocky-custo-passivo, secao "indicador de creditos", bloco Gemini corrigido: apenas RPD (requisicoes por dia), fonte pagina do AI Studio rate-limit, intervalo de 1 dia; sem linha de saldo para o Gemini.
- Detalhado por modelo, sempre os mesmos: Gemini 3.5 Flash Lite e Gemini 3.1 Flash Lite, cota de 500 requisicoes/dia cada (dado da task). Como o registo atual nao tem numeros por modelo, usado/restante mostram "sem registo ainda" — nenhum numero inventado, nada de zero.
- Depois do detalhado, linha "geral" baseada apenas nos dois modelos de 500, cotas separadas e nunca somadas (nada de 1000); modelos de 20 requisicoes/dia ficam fora do geral.
- Preferencia registada na secao: envio preferencial para os dois modelos de 500; os de 20 sao especiais, so em casos especificos.
- Por enquanto so a Muse atualiza o indicador; o Rocky nao atualizou nem mediu nada nesta task — a secao apenas exibe o registo. O arquivo C:\Users\joaoc\sala-tres\creditos_agentes.jsonl nao foi alterado pelo Rocky.
- Formato do registo estendido de forma compativel: campo opcional "modelos" so no registo do Gemini, lista de objetos com modelo, rpd_cota, rpd_usado e rpd_restante (inteiros ou null). Registos sem "modelos" continuam validos (outros agentes inalterados); modelos extra do registo (ex.: os de 20 RPD) aparecem no detalhado na ordem do registo, sem duplicar os dois fixos. A acao registarcreditos aceita o campo e rejeita "modelos" fora do Gemini (teste do builder em sandbox, data antiga, sem tocar no registo atual).
- Data/hora exibida no bloco Gemini com fuso explicito America/Sao_Paulo.
- Verificacao do Rocky apos o build: lercreditos devolve os seis agentes de 2026-12-12, falhas vazias; schema de registarcreditos expoe o campo opcional modelos. Build e auditoria limpos e conferencia visual da secao pelo builder.
- Task movida para review\ para revisao da Muse, nunca direto para done\.
