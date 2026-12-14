# task-114-rocky-decisoes-vigia-sinais-30min

Executor: Rocky
Origem: desenho de Decisoes aprovado pelo Joao Carlos em 2026-12-13 05:46 America/Sao_Paulo. Fase 4 de 4: vigia de sinais e regra de preenchimento a cada 30 minutos. Pre-requisitos: tasks 111, 112 e 113 aprovadas em done.

## Objective

Quadro de Decisoes se mantendo sozinho: vigia barata sem token detecta sinais objetivos novos e acorda so o dono do sinal, Muse ou Rocky, para criar/atualizar a decisao dele. Sem sinal novo, silencio e custo zero.

## Allowed Files

- `C:\Users\joaoc\sala-tres\vigia_decisoes_sinais.py` (arquivo novo, unico codigo desta task)
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- `server.py`, `decisoes_joao.json` editado a mao, `chaves.json`, qualquer outra task
- Acordar Muse ou Rocky em teste alem de uma prova controlada combinada no RESULT
- Criar decisao em nome do outro agente: cada um escreve so as proprias, pelo endpoint da task-111

## Exact Requirements

1. Script sem token, rodando como tarefa agendada do Windows a cada 5 minutos, com lock proprio e trap/limpeza de temporarios desde o nascimento. Sem sinal novo, sai em silencio com rc=0 e sem postar nada.
2. Sinais objetivos observados, cada um com dono:
   - task nova parada em `J:\TacticsPVP_Art\tasks\review\` ha mais de 30 minutos: dono Muse (revisao) ou Rocky se a task for OS_C dele;
   - task nova em `falhou\` sem triagem ha mais de 30 minutos: dono Muse;
   - fila parada: `aprovadas\` com task do Gemini/Copilot sem movimento ha mais de 30 minutos: dono Muse;
   - decisao tomada sem confirmacao ha mais de 30 minutos: dono o destinatario, ou Muse se o destinatario nao tiver retorno vivo;
   - decisao pendente ha mais de 24 horas sem o dono revalidar: dono o solicitante.
3. Estado dos sinais ja avisados em arquivo proprio ao lado do script, para nao acordar de novo pelo mesmo sinal. Sinal que some e volta conta como novo. Sinal resolvido nao gera aviso de resolvido.
4. Aviso ao dono pelo canal ja existente: mensagem `[vigia-decisoes]` na Sala enderecada ao dono, com o sinal, desde quando e a instrucao de criar/atualizar a decisao pelo endpoint, ou resolver sem o Joao e cancelar a decisao se existir. Um aviso por sinal novo, nunca rajada: varios sinais do mesmo dono no mesmo ciclo viram uma mensagem so.
5. Regra dos 30 minutos registrada no RESULT e no cabecalho do script, para a Muse gravar na memoria dos agentes apos a review: a cada ciclo, Muse e Rocky verificam as proprias pendencias que dependem do Joao e mantem o quadro com dono unico, `trava` e `recomendacao` preenchidos; decisao resolvida sem o Joao e cancelada pelo dono; decisao velha e revalidada ou cancelada.
6. Tarefa agendada criada com nome `vigia-decisoes-sinais`, janela oculta, e prova de uma execucao manual com rc=0. Heartbeat simples: arquivo de estado com ultima execucao e sinais ativos, legivel para o painel depois, sem mudar o painel nesta task.
7. Testes: rodar sem sinal novo e provar silencio; simular um sinal com arquivo/pasta de teste sem tocar nas tasks reais e provar um aviso so; rodar de novo e provar que nao repete; `py_compile` rc=0.
8. RESULT com nome da tarefa agendada, provas e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Vigia agendada a cada 5 minutos, sem token, silenciosa sem sinal novo.
- Sinal novo acorda so o dono, uma vez, com instrucao clara; repeticao nao acorda de novo.
- Regra dos 30 minutos escrita e pronta para a memoria dos agentes.
- py_compile rc=0, nenhuma task real tocada em teste.

## Stop Criteria

- Se as tasks 111-113 nao estiverem em done, parar e reportar sem criar nada.
- Se a tarefa agendada nao puder ser criada oculta, parar e reportar sem deixar janela piscando.
- Se qualquer teste acordar agente repetido ou postar rajada, desativar a tarefa agendada, registrar no RESULT e mover para `review\`, sem segunda correcao.
- Um erro so: nao inventar outro sinal nem outro canal.


## RESULT

Executado pelo Rocky em 2026-12-13 06:21:54 -0300 (America/Sao_Paulo).
Pre-requisitos conferidos: tasks 111, 112 e 113 em `done\`.

- Novo unico codigo: `C:\Users\joaoc\sala-tres\vigia_decisoes_sinais.py`
  (SHA256 ab9c380c..., igual ao testado; `py_compile` rc=0 local e no pc00).
  Sem token, lock proprio com limpeza em `finally` (lock velho >10 min
  e removido; corrida simultanea sai rc=0 em silencio), estado/heartbeat
  em `vigia_decisoes_sinais_estado.json` ao lado do script (ultima
  execucao, sinais ativos, ultimo erro; gravacao atomica tmp+replace),
  legivel para o painel depois sem mudar o painel.
- Sinais e donos como pedido: review >30 min (Muse; Rocky se TASK_OS_C
  dele), falhou >30 min (Muse), aprovadas Gemini/Copilot sem movimento
  >30 min (Muse), decisao tomada sem confirmacao >30 min (destinatario,
  ou Muse sem retorno vivo), decisao pendente >24 h sem revalidar
  (solicitante, ou Muse sem retorno vivo; idade por criada_em ou
  flag_em nas legadas). Fonte ilegivel mantem os avisados dela e regista
  o erro no heartbeat, sem re-acordar quando voltar.
- Sem repeticao: sinal avisado fica no estado; some e volta = novo;
  resolvido nao gera aviso. Aviso: UMA mensagem `[vigia-decisoes]` na
  Sala por dono e por ciclo, sinais agrupados com desde quando e a
  instrucao de criar/atualizar pelo endpoint `POST /api/decisoes/criar`
  (dono unico, trava e recomendacao) ou resolver sem o Joao e cancelar
  (`POST /api/decisoes/cancelar`). Posta como Rocky com a chave do Rocky
  (precedente do coracao; chave nunca impressa/gravada). Limitacao
  registada no cabecalho: mensagem do Rocky acorda a Muse e nao o
  Rocky nas vigias atuais, por isso o aviso ao Rocky pede a Muse que
  repasse na Sala; usar a chave dela esta fora das regras. Correcao
  futura (vigia reconhecer [vigia-decisoes] enderecado, ou identidade
  Sistema) fica para decisao da Muse/Joao.
- Baseline da primeira corrida: sinais ja ativos na instalacao ficam
  registados SEM aviso (antigos e ja conhecidos; ex. falhou 86/87/88/100,
  cuja fila ja esta na decisao 2 do quadro). So sinal que aparecer ou
  voltar depois acorda o dono. Na instalacao: 4 sinais baseline
  (falhou 86/87/88/100); a task-89 tinha acabado de cair em falhou
  (06:19), por isso entra como sinal novo se continuar la >30 min.
- REGRA DOS 30 MINUTOS (tambem no cabecalho do script, para a Muse
  gravar na memoria dos agentes apos a review): a cada ciclo, Muse e
  Rocky verificam as proprias pendencias que dependem do Joao e mantem
  o quadro com dono unico, `trava` e `recomendacao` preenchidos;
  decisao resolvida sem o Joao e cancelada pelo dono; decisao velha e
  revalidada ou cancelada.
- Tarefa agendada criada: `vigia-decisoes-sinais`, a cada 5 minutos
  (trigger PT5M conferido no XML), `pythonw.exe` janela oculta como as
  outras vigias, MultipleInstances IgnoreNew. Prova manual real rc=0 em
  silencio (baseline; sala_msgs 28 linhas antes e depois, nenhum post,
  lock limpo); segunda corrida manual rc=0 sem sinal novo; corrida pela
  agenda (`schtasks /run`) atualizou o heartbeat para 06:21:14-03:00,
  erro None, proxima execucao 06:26, sem postar.
- Testes isolados com pastas/decisoes de teste e Sala stub local
  (nenhum agente real acordado, nenhuma task real tocada): baseline
  vazia silencio rc=0; sinais simulados geraram 2 avisos agrupados
  (Muse 4 sinais: review+falhou+aprovadas copilot+pendente velha;
  Rocky 1: tomada sem confirmacao, com pedido de repasse), task Rocky
  em aprovadas ignorada; repetir nao postou de novo; sinal removido e
  reposto postou 1 vez so; lock fresco silencio rc=0; baseline com
  sinal pre-existente nao avisou nem na corrida seguinte. ALL PASS.
