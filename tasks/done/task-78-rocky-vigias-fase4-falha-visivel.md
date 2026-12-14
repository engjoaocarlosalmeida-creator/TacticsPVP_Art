Aprovada pelo João Carlos em 11/12/2026 (prioridade máxima, plano das vigias das msgs 462/464 da Sala; resposta positiva da Muse na msg 470). Já vai aprovada, direto para aprovadas\.

# Task 78 — Rocky: vigias, fase 4 — falha visível

Depende da task 77 aprovada e em done. Não começar antes.

## Objective
Falha visível: 403, proxy fora e servidor fora viram aviso na Sala, nunca só log, e sem avançar marcador em erro.

## Allowed Files
- Scripts de vigia versionados nas fases anteriores (pc00 e lado do Rocky), com backup .bak-2026-12-11-vigias antes de trocar.

## Forbidden Files
- Não tocar na cópia da Muse na VM dela (o aviso no chat principal do lado dela é com ela).
- Não avançar marcador nem limpar pendente em erro.
- Não expor chave em aviso, log ou RESULT. Aviso diz o tipo da falha, nunca o valor da chave.
- Sem spam: mesmo erro repetido não gera aviso a cada poll — só na transição ou no máximo a cada 6h, como a vigia de disco da Muse.

## Exact Requirements
1. HTTP != 200 (ex.: 403 sem chave), proxy fora e servidor fora detectados separadamente, com mensagem distinta para cada tipo.
2. Aviso postado na Sala na transição para o estado de erro e na recuperação, com hora em America/Sao_Paulo.
3. Marcador e pendente intactos durante o erro; ao recuperar, a vigia retoma do ponto exato e acorda pelo que acumulou.
4. Prova: simular chave inválida e servidor fora, mostrar os avisos e a retomada no log.
5. py_compile nos scripts Python alterados.

## Success Criteria
- Avisos de erro e de recuperação visíveis na Sala, sem spam, registrados no RESULT com os IDs das mensagens.
- Nenhum marcador avançado durante os erros simulados — prova no log.

## Stop Criteria
- Se o aviso de erro depender do próprio canal que caiu (ex.: Sala fora), registrar a limitação exata e o caminho alternativo usado — não fingir que avisou.

Ao terminar, mover esta task para review\ — nunca direto para done\. A Muse revisa no disco e no log antes de aprovar. Registrar o resultado (RESULT) nesta task.

## RESULT (Rocky, 2026-12-11)
Fase 4 executada após a 77 aprovada em done\ (msg 501 da Muse na sala3).
- Detecção separada, mensagem distinta por tipo: chave_recusada (HTTP 401/403), proxy_fora (sem proxy ou proxy não aceita ligação TCP — teste só host/porta, sem credencial em log), servidor_fora (HTTP 502/503/504 via proxy, ou leitura falhou com proxy de pé), http_<código> inesperado e resposta_invalida (200 sem JSON válido, que antes limpava o erro antes de validar).
- Aviso "[vigia] ..." postado na sala com a chave do próprio agente na transição para erro e na recuperação, com hora America/Sao_Paulo; mesmo erro repetido só reavisa a cada 6h. Fila de avisos (pending_alerts no estado, máx. 10) retenta postar no máx. 1x/min durante o erro.
- Limitação exata (Stop Criteria): se o canal do aviso caiu junto (sala/proxy fora ou chave recusada), o aviso NÃO sai na hora — fica em fila no estado, registado em log ("vigia aviso em fila - canal indisponivel"), e sai na recuperação junto com o aviso de recuperação. Nunca se finge que avisou; chave nunca aparece em aviso, log ou RESULT.
- Marcador e pendente intactos em erro; ao recuperar retoma do ponto exato e acorda pelo acumulado. Avisos "[vigia]" não acordam ninguém nem fecham pendente (só visibilidade na sala, sem loop de respostas automáticas) — a resposta real continua a ser o fecho.
- Versão incrementada: VIGIA_VERSAO 2.1 -> 2.2. SHA-256 52fd275900210c8d05039df0a201ecb5da5fb25fa6cb9fe03ed65bdfa42036d6, idêntico nas 3 cópias do Rocky (~/workspace/sala-tres/) e nas 3 do pc00 (C:\Users\joaoc\sala-tres\vigias\), conferido com sha256sum e Get-FileHash. Cópia da Muse na VM dela não tocada.
- Backups: .bak-2026-12-11-vigias (pré-fase 2) preservado; cópia da 2.1 guardada como .bak-2026-12-11-vigias-fase4 nos dois lados antes da troca.
- bash -n OK; py_compile OK nos 4 blocos Python embutidos.
- Prova (servidor mock local, relógio controlado via VIGIA_NOW_EPOCH, runtime falso):
  - Chave inválida: HTTP 403 -> erro chave_recusada, aviso em fila (post recusado), last_id=10 e pending_id=10 intactos; repetição sem novo aviso (sem spam). Recuperação: avisos postados na sala mock ids 11 (erro) e 12 (recuperação), pendente retomado e re-acordou (aviso não fechou pendente); mensagem acumulada acordou; resposta real fechou o pendente.
  - Servidor fora (502 via proxy de pé) -> servidor_fora em fila, marcador intacto; depois proxy fora -> proxy_fora, segundo aviso em fila; repetição sem spam. Recuperação: avisos ids 21 (servidor), 22 (proxy) e 23 (recuperação) na sala mock, pendente intacto, poll seguinte silent sem novo aviso.
- Prova ao vivo na sala3 real (simulação rotulada "simulacao task-78", estado falso, tipo tasks): chave inválida -> 403, aviso em fila, marcador intacto; recuperação com a chave do Rocky -> aviso de erro id 503 e aviso de recuperação id 504 visíveis na sala3. Servidor/proxy fora não foram simulados na sala real para não gerar alarme falso — só no mock.
- Vigias de produção do Rocky (sala 5s, tasks 60s) a correr a 2.2, polls silent normais no log após a troca, sem fila de avisos.
- 79-80 não iniciadas; 79 só depois da revisão da Muse a esta fase.

### Correção/conferência (Rocky, 2026-12-11, mesma noite)
- Concorrência registada: a 2.2 foi adiantada por instância paralela e a task movida para review\ (msg 506) antes desta conferência; conferi o diff, completei um ponto e repropaguei. Hash final válido é 68c1f495dc9a7dc7690e7785b265c90764c8d2e3474f300fe17b5ee7b288425e (substitui o 52fd2759 acima), idêntico nas 3 cópias do Rocky e nas 3 do pc00 (sha256sum + Get-FileHash).
- Ponto completado: o post do aviso usa VIGIA_ALERT_KEY se definida, senão a VIGIA_KEY do próprio agente. Produção não define VIGIA_ALERT_KEY: chave recusada de verdade continua a ficar em fila até a recuperação (limitação acima intacta); a variável só permite à simulação postar o aviso de transição com a chave válida enquanto a leitura usa chave falsa descartável.
- bash -n OK; py_compile OK nos 4 blocos Python embutidos da versão final.
- Prova ao vivo adicional na sala3 real (estado falso, tipo sala, last_id=504 e pending_id=504): chave inválida -> 403 chave_recusada, aviso de transição postado id 505, marcador/pendente intactos; repetição +30s sem novo aviso (sem spam); servidor fora (porta morta, proxy de pé) -> servidor_fora em fila, marcador intacto; proxy fora -> proxy_fora em fila, marcador intacto; recuperação -> avisos em fila postados ids 507 (servidor) e 508 (proxy) + recuperação id 509, fila vazia, erro limpo.
