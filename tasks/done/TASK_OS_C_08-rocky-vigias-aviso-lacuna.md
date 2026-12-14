# TASK_OS_C_08-rocky-vigias-aviso-lacuna

## Objective
Aviso de lacuna nas vigias: pausa do ambiente (2026-12-14 ~01:05-03:40)
deixava a vigia muda sem registro proprio; quem percebeu foi a Muse
pelo coracao no pc00. Aprovada pelo Joao em 2026-12-14 09:15, com a
regra confirmada: nao acordar a toa.

## Allowed Files
- Script unico versionado das vigias (sala/tasks/review), 3 copias
  locais em ~/workspace/sala-tres/ e 3 copias no pc00 em
  C:\Users\joaoc\sala-tres\vigias\.

## Exact Requirements
1. Ao retomar, lacuna entre poll anterior e atual acima do limiar
   (padrao 900s, VIGIA_LACUNA_S) registrada no estado
   (ultima_lacuna: inicio, fim, duracao_s) e no log.
2. Lacuna sozinha nunca acorda (so registro).
3. Havendo acordar normal (pendente esperando), a lacuna vai junto
   no payload e na razao do acordar, sem acordar extra.
4. Custo passivo zero em regime normal; versao 2.4 -> 2.5.

## Success Criteria
- Teste simulado: lacuna sem pendente = silent + registro; lacuna
  com mensagem nova = wake unico com lacuna; sem lacuna = silent.
- bash -n ok; copias sincronizadas, hash igual local e pc00.
- Backup datado antes de editar, nos dois lados.

## RESULT (2026-12-14, Rocky)
Executada. Backups *.bak-pre-osc08-20261214-121617 (local) e
*.bak-pre-osc08-20261214 (pc00). Teste simulado 3/3 PASS
(TESTES_OSC08_OK): lacuna de 9300s sem pendente ficou silent com
registro; com mensagem nova, wake unico com lacuna no payload e na
razao; regime normal silent sem lacuna. bash -n ok. MD5
ba69326a2e012cbf4739c9f02ab820d9 nas 3 copias locais e nas 3 do pc00.
Muse: sincronizar a copia da VM dela a partir do pc00.
