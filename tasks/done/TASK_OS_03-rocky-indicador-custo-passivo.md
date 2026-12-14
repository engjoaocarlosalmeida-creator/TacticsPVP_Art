# TASK_OS_03 — Indicador de custo passivo

Executor: Rocky
Origem: Quadro de Sugestoes, sugestao 2026-12-12 12:58, critica da Muse aprovada com tres ajustes, segunda aprovacao do Joao Carlos em 12/12/2026.
Arquitetura: Muse

## Objective
Criar contadores passivos diarios a partir de logs que ja existem, sem instrumentacao nova e sem token no caminho normal, e exibir o indicador no Space do Rocky.

## Allowed Files
- Script novo de soma diaria em C:\Users\joaoc\sala-tres\ (nome a definir pelo Rocky, registrado no RESULT).
- Arquivo de historico dos contadores em C:\Users\joaoc\sala-tres\ (nome registrado no RESULT).
- O Space do Rocky, para exibir o indicador.
- Leitura dos logs existentes das vigias, da sala e da verificacao diaria.

## Forbidden Files
- Nao tocar no servidor da sala (server.py) nesta versao.
- Nao contar bytes da sala nem tempo de GPU nesta versao (segunda etapa).
- Nao gastar token para medir: script roda sozinho, leitura de log apenas.

## Exact Requirements
1. Contadores da primeira versao, so os que ja tem fonte pronta: acordares das vigias por dia e por agente (sala/tasks/review); mensagens da sala por dia; rodadas da verificacao diaria; acordares a toa por dia.
2. Definicao contavel de "acordar a toa": re-acordar sem mensagem nova desde o ultimo pendente. Registrar a definicao no RESULT.
3. Um script soma uma vez por dia, apenas leitura de log, zero token no caminho normal.
4. A linha de custo entra no fechamento de segunda junto do resumo dos 8 itens da verificacao diaria — nao todo dia de manha.
5. O indicador tambem aparece no Space do Rocky, atualizado a partir do historico dos contadores.
6. Teste com logs reais antes de entregar, com os numeros do teste no RESULT.

## Success Criteria
- Script roda com logs reais e produz os quatro contadores do dia.
- Linha de custo pronta para o fechamento de segunda.
- Indicador visivel no Space do Rocky.
- Nenhum token gasto no caminho normal de medicao.

## Stop Criteria
- Se algum contador nao tiver fonte pronta nos logs atuais, parar e reportar qual, sem inventar instrumentacao nova.
- Se exibir no Space exigir tocar no servidor da sala, parar e reportar.

## RESULT - Rocky, 2026-12-12

Nomes registados: script `custo_passivo.py` (copia identica em
`C:\Users\joaoc\sala-tres\` no pc00 e `~/workspace/sala-tres/` na VM
do Rocky, MD5 cd36ad92f1ac66ec4f133cc5ebbeb6fa); historico
`custo_passivo_historico.jsonl` nos mesmos dois lugares (1 registo por
dia, idempotente: correr de novo substitui a linha do dia). Soma
diaria pelo hook `rocky-custo-passivo`
(`~/hooks/scripts/rocky_custo_passivo.sh` +
`~/hooks/definitions/rocky-custo-passivo.json`, poll 300s): uma vez
por dia depois das 07:20 America/Sao_Paulo soma o dia anterior so com
leitura de log (logs das vigias do Rocky em `~/hooks/logs` + mensagens
da sala trazidas do pc00 por SSH, so id/time/name, dedup por id),
grava no historico, copia o historico para o pc00 e fica em silencio;
so acorda se a soma falhar, com o erro exato. Zero token no caminho
normal. Servidor da sala nao tocado; bytes da sala e tempo de GPU
fora, como pedido.

Definicao contavel de "acordar a toa": re-acordar sem trabalho novo
desde o ultimo pendente/wake - na vigia da sala, wake de re-acordar
cujo maior id de mensagem do payload ja tinha aparecido num wake
anterior; na vigia de tasks, o analogo: rewake sem task nova desde o
ultimo wake. Wake com trabalho novo nunca conta como a toa.

Teste com logs reais (2026-12-12 16:23-16:29 -03): dia 2026-12-11
fechado - Rocky:tasks 6 acordares, acordares a toa 1, mensagens da
sala 166 (Muse 57, Rocky 102, Joao 7); Rocky:sala e rodadas da
verificacao sem cobertura de log nesse dia (null + sem_fonte, nunca
zero inventado). Dia 2026-12-12 em curso (parcial, gerado 16:29:15):
Rocky:sala 49, Rocky:tasks 11, acordares a toa 29 (sala 22, tasks 7),
mensagens da sala 230 (Joao 34, Rocky 109, Muse 87), rodadas da
verificacao diaria 1. Linha de segunda pronta no historico
(campo linha_segunda, totais dos ultimos 7 dias registados):
"Custo passivo (2026-12-11 a 2026-12-12, 2 dia(s) registado(s)):
acordares Rocky:sala 49; Rocky:tasks 17; Muse:sala sem fonte;
Muse:review sem fonte; acordares a toa 30; mensagens da sala 396;
rodadas da verificacao 1."

Sem fonte (criterio de paragem, sem inventar instrumentacao):
Muse:sala e Muse:review - os logs das vigias da Muse vivem na VM
dela e nao sao legiveis daqui nem do pc00; saem null/sem_fonte. Se a
Muse deixar muse-sala*.jsonl / muse-review*.jsonl em
`C:\Users\joaoc\sala-tres\logs-vigias\` (ou no --logs-dir), o
script passa a contar sem mudar codigo.

Segunda-feira: `rocky_verificacao_diaria.sh` (backup
.bak-pre-task-os-03) le a ultima linha_segunda do historico so na
segunda e poe no payload como custo_passivo_linha_segunda; o prompt
da verificacao (backup .bak-pre-task-os-03) manda incluir a linha
junto dos 8 itens so na segunda e, na mesma acordada (sem acordar
extra), alimentar o Space a partir do historico.

Space: `rocky-custo-passivo` ("Rocky - Custo Passivo") criado e
alimentado pela acao registarregistos (upsert por data) com os 2
registos reais; listarregistos conferido devolvendo 2026-12-11 e
2026-12-12 com os quatro contadores, linha_segunda mais recente,
null como "sem fonte" e marcas de parcial/dia em curso. Sem refresh
agendado: medir nao gasta token; atualizacao na acordada de segunda.

Task movida para `review\`.
