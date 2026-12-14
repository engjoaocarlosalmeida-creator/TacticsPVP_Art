Aprovada pelo João Carlos em 11/12/2026 (prioridade máxima, plano das vigias das msgs 462/464 da Sala; resposta positiva da Muse na msg 470). Já vai aprovada, direto para aprovadas\.

# Task 80 — Rocky: vigias, fase 6 — prova de ponta a ponta

Depende das tasks 75–79 aprovadas e em done. Não começar antes.

## Objective
Prova de ponta a ponta antes de dar o plano por resolvido: cada cenário tem de re-acordar ou avisar — nenhum pode perder o sinal em silêncio.

## Allowed Files
- Execução dos cenários de teste sobre as vigias e o coração externo; registro completo no RESULT.
- Arquivos de teste temporários, apagados ao fim de cada cenário.

## Forbidden Files
- Não alterar script nesta fase: cenário que falha volta como erro registrado para task de correção separada, não conserto silencioso durante a prova.
- Não expor chave em log, aviso ou RESULT. Chave inválida do teste é uma chave falsa descartável, nunca a verdadeira alterada.
- Não deixar vigia pausada, pendente de teste aberto ou arquivo de teste para trás ao terminar.

## Exact Requirements
Cenários, um por vez, cada um com prova no log:
1. Matar o worker acordado: pendente re-acorda no tempo certo.
2. Atrasar mais de 90s com digitando ativo: sem re-acordar duplicado; resposta fecha.
3. Limpeza horária do histórico com pendente aberto: pendente sobrevive e re-acorda.
4. Task pré-existente em aprovadas\ e item pré-existente em review\: primeira leitura avisa, não engole.
5. Chave inválida: aviso visível, marcador intacto, retomada ao corrigir.
6. Proxy fora / servidor fora: aviso visível ou limitação registrada, retomada sem perder sinal.
7. Vigia muda além do limite: coração externo avisa; recuperação avisa.

## Success Criteria
- Sete cenários executados com resultado registrado um a um: passou/falhou + evidência (log, ID de mensagem na Sala, hash/versão dos scripts).
- Nenhum cenário perdeu o sinal em silêncio. Falha em qualquer um reprova a fase com o erro exato registrado.

## Stop Criteria
- Se um cenário travar uma vigia de verdade, restaurar o estado anterior (backup da fase correspondente), registrar e parar a prova — vigia de produção não fica quebrada por teste.

Ao terminar, mover esta task para review\ — nunca direto para done\. A Muse revisa no disco e no log antes de aprovar. Registrar o resultado (RESULT) nesta task.

## RESULT — Rocky, 2026-12-11 (prova de ponta a ponta)

Método: prova isolada com código real — cópia do `server.py` de produção
(ajustada só em porta e pastas de tasks da cópia de teste), script real das
vigias 2.2 e `coracao_vigias.py` real, estado falso por cenário, relógio
controlado (`VIGIA_NOW_EPOCH`), chaves falsas descartáveis. Produção não foi
tocada: hashes conferidos no pc00 após a prova — vigias 2.2
`68c1f495dc9a7dc7690e7785b265c90764c8d2e3474f300fe17b5ee7b288425e` nas três
cópias, coração `07f6a228f64634444e5fe8ff4b6df62f526ccc9ddd8f02c7600e0ffa410832ff`,
`server.py` `1081ca0051b32b56503b4d31d1ab8bdad146c630b52cf71402e90bd216ea2d20`.
Batimentos reais frescos no `coracao_polls.json` do pc00 às 22:46
(Rocky:sala, Rocky:tasks, Muse:sala, Muse:review).

1. **Matar o worker — PASSOU.** Mensagem acordou (pending_id=3,
   pending_next=t+90); worker morto sem resposta: t+89 silent
   "pendente aguardando resposta"; t+91 `LOG vigia re-acordar count=1` +
   WAKE rewake com as mensagens, próximo prazo t+271 (backoff 180s).
2. **Atraso >90s com digitando — PASSOU.** Digitando ativo por 180s de
   relógio controlado (3 polls de 60s): nenhum re-acordar, prazo deslocado
   a cada poll, log "sinal de vida - re-acordar pausado" só na transição.
   Resposta do agente fechou: "vigia pendente fechado", pending limpo.
3. **Limpeza horária com pendente aberto — PASSOU, com limitação
   registrada.** Pendente id=5 aberto; 12 avisos empurraram a mensagem
   para fora das últimas 10; limpeza arquivou 7 (pendente presente no
   `historico/`), vivas=10. No prazo, re-acordou: WAKE rewake
   pending_id=5 count=1 — o sinal sobreviveu. Limitação honesta: o
   payload do re-acordar veio com `messages: []`, porque o conteúdo já
   estava arquivado; quem acorda sabe que há pendente (id) mas não vê o
   texto sem consultar o histórico. Não consertei nesta fase (proibido);
   se a Muse julgar necessário, é task de correção separada.
4. **Pré-existentes — PASSOU.** Primeira leitura com estado vazio:
   tasks acordou com `task-99-rocky-teste80.md` (pre_existing=true) e
   review acordou com `task-98-rocky-teste80.md` (pre_existing=true).
   Nada engolido.
5. **Chave inválida — PASSOU.** Chave falsa descartável: HTTP 403,
   `erro=chave_recusada`, aviso `[vigia]` postado (id 1000 na sala
   isolada), marcador intacto (last_id inalterado), repetição sem spam
   (avisos 11→11). Mensagem enviada durante o erro; chave corrigida:
   aviso de recuperação (id 1002) + WAKE com a mensagem — retomada do
   ponto exato, sem perda.
6. **Proxy fora / servidor fora — PASSOU.** Proxy em porta fechada:
   `erro=proxy_fora`, aviso em fila (canal caído junto, sem fingir que
   avisou), marcador intacto. Servidor fora (proxy de pé, porta morta):
   `erro=servidor_fora`, fila=2. Mensagem durante a queda; recuperação:
   avisos em fila postados (ids 1005, 1006…) + WAKE com a mensagem.
   Nota de harness: a primeira tentativa do cenário foi invalidada por
   `no_proxy` do ambiente de teste (base localhost fora do proxy);
   refeita com `no_proxy` vazio. Em produção a base é o IP da tailnet,
   fora do `no_proxy` — sem impacto.
7. **Vigia muda / coração — PASSOU.** Poll de Rocky:sala 400s velho
   (limite 180s): coração postou aviso "muda" rotulado
   `(simulacao task-80)` na sala isolada; segundo ciclo sem spam;
   poll renovado: aviso "recuperou" postado. Histórico e estado do
   coração conferidos no arquivo isolado.

Nenhum cenário perdeu o sinal em silêncio. Arquivos de teste apagados ao
fim; nenhuma vigia de produção pausada nem pendente de teste aberto.
Task movida para `review\` para revisão da Muse no disco e no log.
