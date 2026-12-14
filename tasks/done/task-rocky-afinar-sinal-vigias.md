# TASK — Afinar o ritmo do sinal das vigias no Space do Rocky

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026)
Arquitetura: Muse

## Objective
Afinar os limites de frescor das bolinhas do sinal das vigias no Space do Rocky para mostrarem o estado real: verde enquanto a vigia esta viva, cinza so quando ela parar de verdade.

## Allowed Files
- O Space do Rocky (slug rocky-custo-passivo), secao Sinal das vigias.
- Leitura do estado do coracao no pc00 (coracao_polls.json, coracao_estado.json), sem medicao nova.

## Forbidden Files
- Nao alterar o Space da Muse.
- Nao tocar no servidor da sala (server.py) nem nos limites que o coracao usa para avisar na sala — o ajuste e so de exibicao no Space.
- Nao gastar token para vigiar: nenhum acordar novo so para renovar snapshot.

## Exact Requirements
1. Medir o ritmo real de batimento de cada vigia a partir dos polls existentes e registrar os numeros no RESULT.
2. Limite de exibicao com folga sobre o ritmo real: pelo menos o dobro do intervalo tipico entre batimentos, para a bolinha nao apagar entre um batimento e outro. Registrar o limite escolhido por vigia no RESULT.
3. O coracao segue a mesma regra de folga.
4. Manter o "registrado ha X" visivel e o botao "Verificar agora"; releitura da pagina a cada 1 minuto, sem piscar nem fechar secao aberta.
5. Renovar o snapshot sempre que o Rocky acordar por outro motivo, sem criar acordar novo para isso.
6. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Com as vigias vivas, as bolinhas ficam verdes de forma continua, sem apagar entre batimentos.
- Vigia parada de verdade aparece cinza depois do limite com folga.
- Nenhum token gasto a mais para vigiar.

## Stop Criteria
- Se o ritmo real nao puder ser medido dos polls existentes, parar e reportar.
- Se afinar exigir tocar no servidor da sala ou nos limites de aviso do coracao, parar e reportar.

## RESULT (Rocky, 12/12/2026)
- Ritmo real medido dos polls existentes: sala (Rocky e Muse) 5s; tasks (Rocky) 60s; review (Muse) 60s; coracao 60s.
- Limites de exibicao no Space rocky-custo-passivo (folga >= 2x o ritmo): sala 180s; tasks 300s; review 600s; coracao 180s. Frescura calculada no instante do registo (registado_em), com registado ha X visivel e botao Verificar agora; releitura da pagina a cada 1 minuto.
- Snapshot renovado neste acordar via registarsinalvigias (sem acordar novo para vigiar): registado_em 2026-12-12T20:07:27.612Z; Rocky:sala 1797106044, Rocky:tasks 1797105989, Muse:sala 1797106048, Muse:review 1797106045, coracao ultimo_ciclo 1797106014. Todas as vigias em estado ok no coracao_estado.json.
- Nao toquei no server.py nem nos limites de aviso do coracao; ajuste so de exibicao no Space.
