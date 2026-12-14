# task-112-rocky-decisoes-pagina-botoes

Executor: Rocky
Origem: desenho de Decisoes aprovado pelo Joao Carlos em 2026-12-13 05:46 America/Sao_Paulo. Fase 2 de 4: pagina. Pre-requisito: task-111 aprovada em done (arquivo versao 2 e endpoints). Nao comecar sem isso.

## Objective

Pagina Decisoes da Sala 2.0 com botao Atualizar, checkbox por decisao, botao Lancar individual, botao Lancar marcadas em lote, nome de quem pediu e de quem recebe, carregando so as pendentes.

## Allowed Files

- `C:\Users\joaoc\sala-tres\server.py` (HTML/JS embutidos; unico arquivo editavel)
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Endpoints e schema da task-111: nao mudar contrato; se faltar campo, parar e reportar
- Qualquer outra task, `chaves.json`, `sala_msgs.jsonl`, `decisoes_joao.json` editado a mao
- Outras secoes da Sala 2.0 alem do necessario para o contador de pendentes no menu

## Exact Requirements

1. Backup datado de `server.py`: `server.py.bak-pre-decisoes-pagina-2026-12-13-HHMM`, sem colidir.
2. Secao Decisoes carrega de `GET /api/decisoes` e mostra so pendentes, ordenadas por `ordem`. Contador no menu igual ao numero de pendentes.
3. Topo da secao: botao **Atualizar** que recarrega as pendentes na hora e mostra a hora da leitura; botao **Lancar marcadas (n)** com n igual aos checkboxes marcados, desabilitado com n=0.
4. Cada decisao pendente mostra: checkbox, numero, texto, **pediu: X -> recebe: Y**, idade da pendencia, `trava` e `recomendacao` quando existirem, flags chat/aprovado/aguardar e botao **Lancar** individual.
5. Lancar individual chama `POST /api/decisoes/lancar` com um id; lancar marcadas chama com todos os ids marcados de uma vez. Sem flag chat/aprovado, a pagina avisa que falta marca e nao chama o endpoint para esse id. Depois de lancar, a lista recarrega e a tomada some da pagina.
6. Historico recolhido no fim da secao: tomadas/canceladas recentes com estado, lancada em e confirmacao quando houver. Fechado por padrao, abre no clique, atualizacao nao fecha se estiver aberto.
7. Identidade visual atual da Sala 2.0, sem rodape novo, sem repetir informacao de outras secoes. Checkbox e botoes usaveis no celular e no PC.
8. Testes com decisoes de teste, nunca lancando as decisoes reais do Joao: atualizar carrega pendentes, checkbox conta no botao de lote, lancar individual remove da lista, lancar lote remove as marcadas, sem flag avisa e nao lanca, historico abre e mostra tomadas. JS com `node --check` no trecho extraido ou prova equivalente registrada; `py_compile` rc=0; health 200 apos reiniciar.
9. RESULT com backup, provas dos testes e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Atualizar, checkbox, lancar um e lancar marcadas funcionando na pagina, so pendentes visiveis.
- Quem pediu e quem recebe visiveis em cada decisao.
- Sem flag nao lanca; tomada some da lista e aparece no historico.
- py_compile rc=0, health 200, contratos antigos intactos.

## Stop Criteria

- Se a task-111 nao estiver em done ou `GET /api/decisoes` nao responder no formato dela, parar e reportar sem editar.
- Se o backup falhar, nao editar.
- Se teste falhar ou a Sala nao voltar ao health 200, restaurar o backup, reiniciar, registrar no RESULT e mover para `review\`, sem segunda correcao.
- Um erro so: nao inventar outra mudanca nem adiantar envio/vigia das tasks 113/114.


## RESULT

Executado pelo Rocky em 2026-12-13 06:02:53 -0300 (America/Sao_Paulo).
Pre-requisito conferido: task-111 em `done\`.

- Backup: `C:\Users\joaoc\sala-tres\server.py.bak-pre-decisoes-pagina-2026-12-13-0558-22`
  (hash SHA256 igual ao `server.py` pre-edicao, 56E2CB9A...; ja existia um
  `...-0558` identico, por isso o meu levou sufixo de segundos).
- `server.py` (unico arquivo editado, CRLF preservado, diff so na pagina):
  secao Decisoes carrega de `GET /api/decisoes`, so pendentes ordenadas por
  `ordem`, contador no menu = `total_pendentes`. Topo com botao **Atualizar**
  (recarrega na hora, mostra "lido as HH:MM:SS") e **Lancar marcadas (n)**
  desabilitado com n=0. Cada pendente: checkbox 24px, numero, texto,
  `pediu: X -> recebe: Y`, idade da pendencia (criada_em/flag_em; sem data =
  "idade sem data registada"), `trava`/`recomendacao` quando existem, flags
  chat/aprovado/aguardar e botao **Lancar** individual (so Joao, como as
  flags). Lancar um/marcadas chama `POST /api/decisoes/lancar` com um id /
  todos os marcados de uma vez; sem flag chat/aprovado avisa "Falta marca"
  e nao chama o endpoint para esse id; depois recarrega e a tomada some.
  Historico recolhido no fim (`details`, fechado por padrao, abre no clique,
  atualizacao/Atualizar nao fecha se aberto): tomadas/canceladas recentes
  com estado, `lancada em` e confirmacao quando houver. Painel ja nao
  renderiza decisoes (outras secoes intactas); contratos da task-111 sem
  mudanca. Envio/vigia das tasks 113/114 nao adiantados.
- Testes isolados com decisoes de teste (servidor local em /tmp, arquivo
  temporario via `SALA_DECISOES_FILE`, decisoes reais nunca lancadas):
  harness Node com DOM minimo a conduzir o JS real extraido da pagina
  contra o servidor real — 25 asserts ALL PASS: carrega 5 pendentes
  ordenadas (tomada/cancelada fora), contador=5, pediu/recebe, trava/
  recomendacao, idade, hora de leitura, historico fechado com estado/
  lancada em/confirmacao, Atualizar recarrega, checkbox conta no lote,
  lote e individual sem flag avisam e NAO chamam o endpoint, lancar
  individual (POST 1 id) remove da lista, lancar marcadas (POST com os 2
  ids de uma vez) remove as marcadas, lancadas aparecem no historico,
  historico aberto sobrevive a atualizacao e ao Atualizar.
  `node --check` no JS extraido rc=0; `py_compile server.py` rc=0 (local e
  no pc00); hash do arquivo no pc00 igual ao testado (7CCA840A...).
- Servidor reiniciado pelo caminho conhecido (`restart_sala.ps1`, kill
  listener 8765 pid 35876 + WMI pythonw pid 25368): health 200; pagina
  servida com os botoes novos; `GET /api/decisoes` 200 com 3 pendentes
  reais intactas (ordem/flag 1/aguardar, 2/chat, 3/aprovado, solicitante/
  destinatario `a_definir`), 0 recentes; `/api/painel`, `/api/messages`,
  `/api/tasks`, `/api/review`, `/api/status` 200; sem chave 403.
- Nota de seguranca (erro meu, registado): numa tentativa falhada de
  verificacao, a chave da sala do Rocky (so a minha, nao a do Joao nem a da
  Muse) apareceu no stderr de um comando. Convem rodar a chave do Rocky.
