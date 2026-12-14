# task-113-rocky-decisoes-lancamento-retorno

Executor: Rocky
Origem: desenho de Decisoes aprovado pelo Joao Carlos em 2026-12-13 05:46 America/Sao_Paulo. Fase 3 de 4: lancamento com retorno e confirmacao. Pre-requisitos: tasks 111 e 112 aprovadas em done.

## Objective

Ao lancar pelo botao, a decisao chega a quem pediu retorno, com confirmacao de recebimento e alerta se ninguem confirmar em 30 minutos. Marcar flag sozinha nao lanca mais: quem lanca e o botao do Joao.

## Allowed Files

- `C:\Users\joaoc\sala-tres\server.py` (unico arquivo de codigo editavel)
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Schema/endpoints da task-111 e pagina da task-112 alem do ajuste minimo para mostrar confirmacao/alerta
- Qualquer outra task, `chaves.json`, `decisoes_joao.json` editado a mao
- Lancar, confirmar ou cancelar decisao real do Joao em teste

## Exact Requirements

1. Backup datado de `server.py`: `server.py.bak-pre-decisoes-lancamento-2026-12-13-HHMM`, sem colidir.
2. Desligar o lancamento automatico ao marcar flag: `POST /api/decisao` e o fio `_vigia_decisoes` nao postam mais `[decisao]` so porque a flag foi marcada. O fio pode continuar existindo apenas para o alerta de sem-confirmacao do item 5, sem lancar nada sozinho.
3. Lancamento pelo endpoint da task-111 passa a enviar, uma unica vez por decisao tomada:
   - destinatario `muse`: mensagem `[decisao]` na Sala enderecada a Muse, com numero, flag, texto e id; a vigia da Sala acorda a Muse, que leva ao chat principal quando a flag for chat e executa quando for aprovado.
   - destinatario `rocky`: mensagem `[decisao]` na Sala enderecada ao Rocky, mesmos dados; a vigia dele acorda.
   - destinatario `gemini`, `copilot` ou `hydrogen`: mensagem `[decisao]` na Sala enderecada a Muse e Rocky com o destinatario nomeado, para virar task no padrao unico; executor sem retorno vivo nao recebe direto.
   - Gravar `canal_lancamento` e o id da mensagem da Sala na decisao.
4. Anti-duplicacao: relancar id tomado, reiniciar o servidor ou o fio de vigia nao reenvia mensagem. O registro existente `decisoes_lancamentos.json` pode ser reutilizado ou aposentado com migracao registrada no RESULT, sem perder o historico.
5. Confirmacao: quem recebe confirma pelo endpoint da task-111. Decisao tomada sem confirmacao ha mais de 30 minutos aparece marcada como "lancada sem confirmacao" no historico da pagina e no `GET /api/decisoes`, sem voltar a pendente e sem reenviar sozinha.
6. Testes com decisoes de teste e destinatarios de teste quando possivel, sem acordar agente a toa alem do necessario para provar um envio: marcar flag nao posta nada; lancar posta uma vez; relancar nao posta de novo; confirmar grava quem/quando; decisao tomada antiga sem confirmacao aparece com o alerta. `py_compile` rc=0, health 200 apos reiniciar, contratos antigos intactos.
7. RESULT com backup, provas e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Botao lanca e a decisao chega a quem pediu, uma vez so, com canal e mensagem registrados.
- Marcar flag sem lancar nao envia nada.
- Confirmacao gravada; sem confirmacao em 30 minutos vira alerta visivel, sem reenvio automatico.
- py_compile rc=0, health 200.

## Stop Criteria

- Se as tasks 111/112 nao estiverem em done, parar e reportar sem editar.
- Se o backup falhar, nao editar.
- Se teste falhar ou a Sala nao voltar ao health 200, restaurar o backup, reiniciar, registrar no RESULT e mover para `review\`, sem segunda correcao.
- Um erro so: nao inventar outro canal nem adiantar a vigia de sinais da task-114.

## RESULT

Executado pelo Rocky em 2026-12-13 06:10 -0300 (America/Sao_Paulo).
Pre-requisitos conferidos: tasks 111 e 112 em `done\`.

- Backup: `C:\Users\joaoc\sala-tres\server.py.bak-pre-decisoes-lancamento-2026-12-13-0607`
  (SHA256 7CCA840A..., igual ao `server.py` pre-edicao). Primeira tentativa
  de backup falhou por quoting do PowerShell, sem tocar em nada; refeito
  com caminho fixo e hash conferido antes de editar.
- `server.py` (unico arquivo de codigo editado, CRLF preservado, hash
  38FF53E1... igual ao testado): marcar flag sozinha nao lanca mais —
  `POST /api/decisao` so grava a flag (`lancamento_msg_ids: []`),
  `lancar_decisoes_pendentes` virou no-op e o fio `_vigia_decisoes` so le
  o alerta de sem-confirmacao (60s), nunca posta nem relanca. Quem lanca
  e o botao: `POST /api/decisoes/lancar` posta UMA mensagem `[decisao]`
  na Sala em nome do Joao, com numero, flag, texto, id, solicitante e
  destinatario — enderecada a Muse ou ao Rocky quando sao o
  destinatario (chat = levar ao chat principal, aprovado = executar sem
  perguntar de novo; a vigia da Sala acorda quem recebe); para
  gemini/copilot/hydrogen vai enderecada a Muse e Rocky com o
  destinatario nomeado, para virar task no padrao unico (sem retorno
  vivo nao recebe direto); legado `a_definir`/`joao` idem, nomeado.
  Grava `canal_lancamento` (`sala3`, ou `sala3:<canal>`) e o novo
  `mensagem_lancamento_id` na decisao (migracao do servidor acrescenta o
  campo null as existentes; nada editado a mao).
- Anti-duplicacao: `decisoes_lancamentos.json` reutilizado sem perder
  historico — entradas antigas `id|flag|flag_em` ficam intactas e os
  lancamentos pelo botao gravam em `lancamentos_botao` por id (versao 2
  na primeira gravacao); relancar id tomado devolve `ja_tomada` sem
  postar, e registo existente sem estado gravado fecha sem reenviar.
  Reiniciar o servidor nao reenvia (provado em teste isolado).
- Confirmacao pelo endpoint da task-111 (quem/quando gravados,
  idempotente); para destinatario sem retorno vivo
  (gemini/copilot/hydrogen/a_definir/joao) confirma Muse ou Rocky, quem
  pegou na mensagem — terceiro continua recusado. Tomada sem
  confirmacao ha mais de 30 min aparece com `sem_confirmacao: true` e
  `alerta_sem_confirmacao: "lancada sem confirmacao"` no
  `GET /api/decisoes` e como `lancada sem confirmacao (>30 min)` no
  historico da pagina (com `msg sala #id`), sem voltar a pendente e sem
  reenvio automatico.
- Testes isolados (servidor local em /tmp, decisoes/chaves/mensagens de
  teste, nenhum agente real acordado, nenhuma decisao real lancada):
  marcar flag nao posta; alerta antiga >30 min sem confirmacao sem
  reenvio nem voltar a pendente (recente e confirmada sem alerta);
  lancar muse posta 1 enderecada com numero/flag/texto/id; relancar nao
  reenvia; lote rocky/gemini/hydrogen/a_definir enderecados como acima;
  canal+msg_id gravados e historico antigo do registo preservado;
  confirmar destinatario + proxy + terceiro recusado + idempotente;
  pagina com alerta no historico; contratos antigos 200; restart nao
  reenvia e flag pos-restart nao posta. ALL PASS.
  `py_compile server.py` rc=0 (local e pc00).
- Servidor reiniciado pelo caminho conhecido (`restart_sala.ps1`, killed
  25368, WMI pid 31712): health 200; pagina servida com o alerta novo;
  `/api/messages`, `/api/status`, `/api/tasks`, `/api/review`,
  `/api/painel`, `/api/decisoes` 200; sem chave 403; lancar como Rocky
  403. Decisoes reais intactas: 4 pendentes (1 aguardar, 2 chat,
  3 aprovado, 4 aguardar/rocky), 0 recentes, nada lancado de verdade;
  registo de lancamentos real ainda versao 1 com as 2 entradas antigas.
- Vigia de sinais da task-114 nao adiantada.
