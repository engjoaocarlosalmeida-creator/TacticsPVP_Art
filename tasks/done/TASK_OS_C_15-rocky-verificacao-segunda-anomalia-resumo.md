# TASK_OS_C_15-rocky-verificacao-segunda-anomalia-resumo

Estado: review
Aprovacao: Joao, 2026-12-14 12:13 (rodada 2 item 3, execucao direta OS_C)
Executor: Rocky

## Objective
Verificacao das 07:30: segunda-feira com anomalia nao pode engolir o
resumo semanal. Um so wake com resumo completo + anomalias juntos;
alimentacao do Space por carona continua na mesma acordada.

## Defeito provado no codigo
`~/hooks/scripts/rocky_verificacao_diaria.sh`, bloco final:
- anomalia nova em segunda acordava so como tipo=anomalia; o caminho
  do resumo_semanal ficava inalcancavel (wake encerra a rodada) e o
  Space nao era alimentado.
- anomalia repetida em segunda caia no wake de resumo dizendo
  "sem anomalias", falso, e o prompt ignorava as anomalias do payload.

## Allowed Files
- ~/hooks/scripts/rocky_verificacao_diaria.sh
- ~/hooks/definitions/rocky-verificacao-diaria.json

## Forbidden Files
- ~/workspace/manutencao/verificacao_diaria.py (sondas intactas)
- qualquer outro hook, vigia ou arquivo do pc00

## Exact Requirements
1. Decisao unica de acordar: segunda sempre um so wake —
   resumo_semanal sem anomalia, resumo_semanal_com_anomalias com
   anomalia (nova ou repetida), payload com anomalias e detalhes.
2. Dia comum: anomalia nova acorda tipo=anomalia; repetida continua
   sem re-acordar; sem anomalia, silencio.
3. Prompt do hook trata o tipo combinado: anomalias + resumo dos
   8 itens + linha de custo + Space por carona, mesma acordada.
4. Backup datado antes de editar; teste simulado dos cenarios.

## Success Criteria
- Teste simulado extraindo o bloco real de decisao: 6/6 PASS
  (segunda sem/nova/repetida, dia comum nova/repetida/sem).
- bash -n e JSON validos.

## Stop Criteria
- Se wake/silent nao encerrarem a rodada, parar e reportar.

## RESULT
- Backups: rocky_verificacao_diaria.sh.bak-pre-osc15-20261214-1213 e
  rocky-verificacao-diaria.json.bak-pre-osc15-20261214-1213.
- Bloco de decisao reescrito com marcadores [decisao-inicio/fim];
  segunda acorda uma vez so, tipo combinado quando ha anomalia.
- Prompt do hook ganhou o tratamento do tipo combinado;
  presentation_locale corrigido pt-PT -> pt-BR no caminho.
- Prova: teste simulado 6/6 PASS sobre o bloco extraido do script
  real (wake/silent stub encerrando, como no runtime); bash -n ok;
  json.tool ok. Sondas e verificacao_diaria.py intactos.
- Ressalva: prova ao vivo so na proxima segunda 07:30; o resumo de
  hoje (segunda) ja tinha saido como anomalia antes do conserto.
