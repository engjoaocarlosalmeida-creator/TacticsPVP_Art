# task-111-rocky-decisoes-arquivo-v2-endpoints

Executor: Rocky
Origem: desenho de Decisoes aprovado pelo Joao Carlos no chat principal em 2026-12-13 05:46 America/Sao_Paulo. Fase 1 de 4: arquivo e endpoints. Pagina e botoes sao a task-112, envio e confirmacao a task-113, vigia de sinais a task-114. Nao adiantar as outras fases.

## Objective

Evoluir `decisoes_joao.json` (raiz da sala) para a versao 2, com estado pendente/tomada/cancelada, quem pediu e quem recebe, e endpoints serializados no servidor para ler, criar, marcar flag, lancar e confirmar. Sem mudar a pagina nesta task.

## Allowed Files

- `C:\Users\joaoc\sala-tres\server.py` (unico arquivo de codigo editavel)
- `C:\Users\joaoc\sala-tres\decisoes_joao.json` apenas pela migracao executada pelo proprio servidor/codigo, nunca editado a mao
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Qualquer outra task em `aprovadas\`, `rascunho\`, `falhou\`, `review\`, `done\` ou `canceladas\`
- `C:\Users\joaoc\sala-tres\chaves.json`, `sala_msgs.jsonl`, `decisoes_lancamentos.json` (leitura permitida, escrita nao nesta task)
- Pagina/HTML/JS da Sala: nenhuma mudanca visual nesta task
- Flags atuais das 3 decisoes existentes: migracao preserva flag e flag_em exatamente

## Exact Requirements

1. Backup datado de `server.py` antes de editar: `server.py.bak-pre-decisoes-v2-2026-12-13-HHMM`, sem colidir.
2. Schema versao 2 de cada decisao: `id`, `ordem`, `linha`, `solicitante`, `destinatario`, `criada_em`, `estado` (`pendente`, `tomada` ou `cancelada`), `flag` (`chat`, `aprovado` ou `aguardar`), `flag_em`, `lancada_em`, `canal_lancamento`, `confirmada_por`, `confirmada_em`, `trava` (o que trava se nao decidir, pode ser vazio), `recomendacao` (pode ser vazio), `origem` (referencia task/mensagem, pode ser vazio).
3. Migracao automatica e idempotente da versao 1: as 3 decisoes atuais ganham `estado: pendente`, `solicitante: a_definir`, `destinatario: a_definir`, demais campos novos vazios/null, preservando `id`, `ordem`, `linha`, `flag` e `flag_em`. Rodar a migracao duas vezes nao muda nada na segunda.
4. Toda escrita do arquivo passa pelo servidor, serializada por lock e gravacao atomica (tmp + replace), como `marcar_decisao` ja faz. Nenhum caminho novo escreve direto sem lock.
5. Endpoints, todos exigindo chave valida como as rotas atuais do painel:
   - `GET /api/decisoes`: devolve pendentes ordenadas por `ordem`, tomadas/canceladas recentes (ultimas 20) e `lido_em`.
   - `POST /api/decisoes/criar`: agente identificado pela chave cria decisao propria; exige `linha`, `solicitante` e `destinatario` iguais ao agente que chama ou explicitamente outro destinatario conhecido (muse, rocky, gemini, copilot, hydrogen, joao); `id` unico gerado/validado sem duplicar; nasce `pendente` e `aguardar`. Joao tambem pode criar.
   - `POST /api/decisoes/lancar`: so o Joao; corpo com lista de `ids` (um ou varios, lote); cada id precisa estar `pendente` e com flag `chat` ou `aprovado`; sem flag valida, esse id volta com erro e continua pendente; lancada vira `tomada` com `lancada_em` gravado. Idempotente: lancar de novo um id ja tomado nao muda nada e devolve o estado atual. Nesta task, lancar so muda estado e registra; o envio a quem pediu e a task-113.
   - `POST /api/decisoes/confirmar`: o destinatario confirma recebimento de decisao tomada; grava `confirmada_por` e `confirmada_em`; confirmar de novo nao muda a primeira confirmacao.
   - `POST /api/decisoes/cancelar`: so o solicitante ou o Joao; pendente vira `cancelada` e sai da lista de pendentes.
6. `POST /api/decisao` atual continua funcionando com o mesmo contrato (so o Joao marca flag). `GET /api/painel` continua devolvendo decisoes, agora so pendentes na lista principal, com contador de pendentes correto.
7. Testes sem tocar nas decisoes reais do Joao: usar copia temporaria do arquivo de decisoes apontada por variavel de ambiente ou parametro de teste, nunca lancar/cancelar as 3 decisoes reais. Provar: migracao preserva flags, criar, marcar flag, lancar um, lancar lote com um id sem flag (erro so nele), relancar idempotente, confirmar, cancelar, painel so com pendentes.
8. `py_compile` do `server.py` rc=0 e health da Sala 200 apos reiniciar o servidor pelo caminho ja conhecido, sem derrubar contratos antigos (`/api/messages`, `/api/tasks`, `/api/review`, `/api/status`, `/api/painel`).
9. RESULT neste arquivo com backup, saidas dos testes e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Arquivo versao 2 com estado, solicitante e destinatario; migracao preservou as 3 decisoes e flags.
- Endpoints de ler, criar, lancar (um e lote), confirmar e cancelar funcionando com as regras de quem pode.
- Lancamento idempotente e sem flag nao lanca.
- Contratos antigos intactos, py_compile rc=0, health 200.

## Stop Criteria

- Se o `server.py` no disco nao tiver `painel_decisoes`, `marcar_decisao` e `lancar_decisoes_pendentes`, parar e reportar sem editar.
- Se o backup falhar, nao editar.
- Se qualquer teste falhar ou a Sala nao voltar ao health 200, restaurar o backup, reiniciar, registrar o erro no RESULT e mover para `review\` mesmo assim, sem segunda correcao.
- Um erro so: nao diagnosticar alem do registrado, nao inventar outra mudanca, nao adiantar pagina/envio/vigia.


## RESULT

Executado pelo Rocky em 2026-12-13 05:53:35 -0300 (America/Sao_Paulo).

- Backup: `C:\Users\joaoc\sala-tres\server.py.bak-pre-decisoes-v2-2026-12-13-0552`
- `server.py`: schema v2 (estado/solicitante/destinatario/criada_em/lancada_em/
  canal_lancamento/confirmada_por/confirmada_em/trava/recomendacao/origem),
  migracao automatica idempotente sob `_decisoes_lock` + gravacao atomica,
  endpoints `GET /api/decisoes`, `POST /api/decisoes/criar|lancar|confirmar|cancelar`
  (todos com chave; lancar so Joao, lote com erro por id, idempotente;
  confirmar so destinatario, idempotente; cancelar so solicitante/Joao).
  `POST /api/decisao` e `GET /api/painel` mantidos; painel lista so pendentes
  com contador de pendentes. Vigia de flags so posta decisoes pendentes.
  `SALA_DECISOES_FILE`/`SALA_LANCAMENTOS_FILE` permitem copia temporaria em teste.
- Testes em copia temporaria (decisoes reais intactas): migracao preserva
  id/ordem/linha/flag/flag_em das 3 e e idempotente (hash igual na 2a leitura);
  criar (solicitante alheio, destinatario desconhecido e id duplicado recusados);
  marcar flag; lancar lote com um sem flag (erro so nele, continua pendente);
  relancar idempotente (mesmo lancada_em); lancar nao-Joao recusado;
  confirmar destinatario + idempotente + terceiro recusado; cancelar
  solicitante + terceiro recusado; painel so pendentes; recentes
  tomada+cancelada. ALL PASS.
- `py_compile server.py` rc=0. Servidor reiniciado pelo caminho conhecido
  (kill listener 8765 + WMI pythonw, pid novo 35876): health 200;
  `GET /api/decisoes` 200 (3 pendentes, 0 recentes), `/api/painel` 200
  (3 decisoes, pendentes=3), `/api/messages`, `/api/tasks`, `/api/review`,
  `/api/status` 200; sem chave 403; lancar como Rocky 403;
  `POST /api/decisao` como Rocky 403 (contrato antigo).
- Arquivo real migrado pelo servidor para versao 2: 3 decisoes pendentes,
  solicitante/destinatario `a_definir`, flags preservadas exatamente
  (aguardar/null, chat/2026-12-13T05:19:15-03:00,
  aprovado/2026-12-13T05:18:57-03:00). Nada lancado/cancelado de verdade.
- Pagina/botoes (112), envio/confirmacao (113) e vigia de sinais (114)
  nao adiantados.
