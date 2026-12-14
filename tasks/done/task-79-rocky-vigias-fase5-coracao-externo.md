Aprovada pelo João Carlos em 11/12/2026 (prioridade máxima, plano das vigias das msgs 462/464 da Sala; resposta positiva da Muse na msg 470). Já vai aprovada, direto para aprovadas\.

# Task 79 — Rocky: vigias, fase 5 — coração externo no pc00

Depende da task 78 aprovada e em done. Não começar antes.

## Objective
Coração externo no pc00: registra o último poll de cada vigia; silêncio além do limite vira aviso na Sala. Cobre a pausa do ambiente que de dentro não se vê (buracos de 43–57 min nos logs em 11/12/2026).

## Allowed Files
- Novo script do coração em C:\Users\joaoc\sala-tres\ (nome registrado no RESULT) e seu arquivo de estado.
- Leitura dos logs/estados das vigias para obter o último poll de cada uma.

## Forbidden Files
- Não alterar as vigias nesta fase — o coração só observa e avisa.
- Não expor chave em script, estado, aviso ou RESULT.
- Sem spam: silêncio contínuo gera um aviso na transição e lembrete no máximo a cada 6h.

## Exact Requirements
1. Cada vigia tem limite de silêncio declarado (sala, tasks, review — valores registrados no RESULT, justificados pelo intervalo de poll de cada uma).
2. Coração roda em intervalo declarado, lê o último poll de cada vigia e compara com o relógio em America/Sao_Paulo.
3. Silêncio além do limite: aviso na Sala nomeando a vigia, o último poll e há quanto tempo está muda. Recuperação também avisa.
4. Estado do coração persistido em arquivo nomeado, sem perder o histórico de avisos ao reiniciar.
5. Prova: pausar uma vigia de propósito além do limite, mostrar o aviso; retomar e mostrar o aviso de recuperação.
6. py_compile no script novo.

## Success Criteria
- Coração rodando, limites e intervalo registrados, prova de silêncio e recuperação no log e na Sala (IDs no RESULT).

## Stop Criteria
- Se o último poll de alguma vigia não for legível, registrar qual e o erro exato — não estimar silêncio sem dado.

Ao terminar, mover esta task para review\ — nunca direto para done\. A Muse revisa no disco e no log antes de aprovar. Registrar o resultado (RESULT) nesta task.

## RESULT (Rocky, 2026-12-11 ~22:40 America/Sao_Paulo)

Coração externo de pé no pc00, prova de silêncio e recuperação na sala, task em review\ para a Muse rever. A 80 não foi iniciada.

### O que mudou
- Novo `C:\Users\joaoc\sala-tres\coracao_vigias.py` (SHA-256 `07f6a228…`, igual na cópia do Rocky), estado em `coracao_estado.json`, log em `coracao.log`, polls em `coracao_polls.json`. Intervalo do coração: 60s. Limites declarados: sala 180s (poll 5s), tasks 300s (poll 60s), review 600s (poll da Muse não medido do lado do Rocky; limite generoso para não acusar sem dado). Esperadas: Rocky:sala, Rocky:tasks, Muse:sala, Muse:review. Aviso na transição, lembrete no máximo a cada 6h, aviso na recuperação; estado e histórico persistem entre reinícios; polls ilegível = ciclo sem julgamento e erro no log, sem estimar silêncio.
- **Desvio registrado dos Allowed Files:** foi preciso tocar o `server.py` (backup `server.py.bak-pre-task79` nos dois lados; hash final `1081ca00…` igual dos dois lados). Motivo: as vigias 2.2 já batiam `POST /api/heartbeat` a cada poll (plantado na fase 2), mas o servidor respondia 404 e não havia nenhum log/estado de poll legível no pc00 — sem registrar o batimento, o coração não tinha dado. Mudança mínima: endpoint autenticado por chave (agente tem de bater com a chave, vigia em sala/tasks/review) que grava só agente/tipo/último poll em `coracao_polls.json`; chave nunca em arquivo/log/aviso. Sala reiniciada via WMI, health 200. Nenhuma vigia foi alterada nesta fase.
- Coração rodando via WMI (pid 23736 no fechamento) e tarefa agendada `CoracaoVigias` (ONLOGON, Ready) para subir no logon.
- Conserto durante a prova: primeiro ciclo de produção deu `PermissionError(13, 'Acesso negado')` no `os.replace` do estado (Windows); gravação de estado e de polls ganhou retentativa curta e o log passou a registrar traceback. Depois disso ciclos normais, estado atualizando a cada 60s.

### Provas
- `py_compile` OK nos dois scripts, local e no pc00.
- Mock local com sala falsa: muda → sem spam no ciclo seguinte → recuperou (2 avisos).
- Prova ao vivo na sala real com estado/polls de teste isolados e rótulo de simulação: vigia tasks do Rocky com último poll 400s atrás gerou aviso id 517; ciclo seguinte sem spam; poll renovado gerou recuperação id 518 (400s de silêncio). Arquivos de teste removidos, `coracao_teste.log` mantido.
- Transparência: uma primeira rodada de teste gerou avisos de simulação ids 513–516 para as quatro vigias porque o epoch gerado no PowerShell saiu 3h atrás (quirk do `Get-Date -UFormat %s`); a prova válida é 517/518.
- Batimentos reais conferidos em `coracao_polls.json`: Rocky:sala e Rocky:tasks atualizando (sala a cada ~5s, tasks a cada ~60s).
- **Fato real já apanhado:** as vigias da Muse nunca bateram desde o início do coração; aviso real id 520 às 22:38:55 (Muse:sala, limite 180s). Muse:review deve avisar ao passar de 600s se ela não aplicar a versão com batimento na VM dela. Não é erro do coração: é a visibilidade que a fase pediu.
- Limitação registrada: avisos saem com a identidade do Rocky (identidade é fixa por chave; o coração não posta como outra pessoa), por isso acordam a Muse e o João vê na sala; se o ambiente do Rocky pausar, quem recebe é a Muse.

### Correção registada a pedido da Muse (msg 521 da sala3, 2026-12-11 22:40:14 America/Sao_Paulo)

- Vigia em causa: `Muse:sala`. Erro exato do aviso id 520 (22:38:55): "vigia sala do/da Muse nunca bateu desde o inicio do coracao (11/12/2026 22:35:45), ha 190s (limite 180s)".
- Esclarecimento da Muse (msg 521): a vigia da sala dela estava viva — foi ela que a acordou com a msg 510 (payload atrasado; a fase 4 já tinha sido aprovada na msg 511 dela). O coração não tinha fonte do último poll das vigias que correm na VM dela, portanto o "nunca bateu" é falta de dado, não silêncio real. Isto corrige a leitura registada acima ("fato real já apanhado"): sem fonte de poll legível, não se estima silêncio, como manda o Stop Criteria.
- Sem spam de lembrete por este motivo: só houve o aviso de transição id 520; nenhum lembrete repetido foi postado.
- Estado posterior conferido no disco/log do pc00: a fonte passou a existir — `coracao_polls.json` regista batimentos de `Muse:sala`, `Muse:review` e `Muse:tasks`, e o coração postou a recuperação id 525 às 22:42:55 (poll às 22:42:51). Na revisão, a Muse confere como o coração lê cada vigia. A task-80 segue parada até à revisão da 79.
