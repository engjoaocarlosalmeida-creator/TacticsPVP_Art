# task-117-rocky-decisoes-conteudo-fecho

Executor: Rocky
Origem: desenho aprovado pelo Joao Carlos no chat principal em 2026-12-13 12:29 America/Sao_Paulo: coluna "Sua decisao" na pagina de Decisoes e fecho com resultado, para o circuito de decisao fechar no arquivo.

## Objective

Gravar o conteudo da decisao do Joao no arquivo de decisoes, nao so a flag: opcoes estruturadas mais texto livre, mesmo id sempre, e fechar o circuito com resultado e estado concluida.

## Allowed Files

- `C:\Users\joaoc\sala-tres\server.py` (unico arquivo de codigo editavel)
- `C:\Users\joaoc\sala-tres\decisoes_joao.json` somente para migracao compativel, se necessaria, com backup datado antes
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Chaves, mensagens da Sala e qualquer decisao real: nao lancar, nao alterar flag, estado ou conteudo das 4 decisoes existentes
- Despachante, vigias e pagina alem da secao Decisoes: nao tocar
- Id de decisao existente: nunca trocar; conteudo novo e mesma decisao, mesmo id, com historico

## Exact Requirements

1. Backup datado de `server.py` antes de editar, sem colidir: `server.py.bak-pre-decisoes-conteudo-2026-12-13-HHMM`. Se migrar o JSON, backup datado dele tambem.
2. Schema compativel para tras: decisao pode ter `opcoes` (lista de {id, rotulo}), `opcao_escolhida`, `decisao_joao`, `decidido_em`, `historico_decisao`, `resultado`, `concluida_em`. Campo ausente nas decisoes antigas e valido, sem quebrar leitura nem pagina.
3. Endpoint de criacao aceita `opcoes` opcionais. Endpoint novo, somente Joao, para gravar a decisao dele numa decisao existente: opcao escolhida valida contra `opcoes` quando existirem, texto livre opcional, `decidido_em` automatico America/Sao_Paulo, versao anterior guardada em `historico_decisao`, mesmo id, escrita serializada como os demais endpoints de decisoes.
4. Pagina Decisoes ganha a coluna "Sua decisao" entre a linha da decisao e as flags: radios das opcoes quando existirem, caixinha de texto livre, botao ou gravacao ao sair do campo, e horario da decisao gravada. Sem opcoes, so o texto.
5. Lancamento leva a escolha junto na mensagem `[decisao]`: opcao escolhida e texto do Joao, quando existirem. Sem conteudo gravado, lancamento continua como hoje.
6. Fecho: endpoint para quem confirmou o recebimento registrar `resultado`, com `concluida_em` automatico e estado `concluida`; pagina mostra resultado e fecho no historico. Decisao concluida sai das pendentes como a tomada sai hoje.
7. Testes isolados, sem tocar nas decisoes reais: criar decisao de teste com opcoes, gravar escolha e texto, mudar a escolha provando mesmo id e historico, lancar em ambiente de teste ou provar a montagem da mensagem sem postar na Sala real, registrar resultado e provar estado concluida. `py_compile` rc=0.
8. RESULT neste arquivo com backup, saidas dos testes e horario America/Sao_Paulo; mover um so para `review\`, nunca `done\`.

## Success Criteria

- Pagina grava opcao e texto do Joao no arquivo, mesmo id, com historico de mudanca.
- Lancamento carrega a escolha; confirmacao e resultado fecham o circuito ate concluida.
- Decisoes antigas intactas, nenhuma lancada em teste, leitura compativel.
- py_compile rc=0, testes isolados passando.

## Stop Criteria

- Se os endpoints de decisoes no disco nao forem os da versao 2 descrita, parar e reportar sem editar.
- Se o backup falhar, nao editar.
- Se qualquer teste falhar, restaurar o backup, registrar no RESULT e mover para `review\`, sem segunda correcao.
- Um erro so: nao inventar outro schema nem outro circuito.

## RESULT (Rocky, 2026-12-13 12:34 America/Sao_Paulo)

Feito em `C:\Users\joaoc\sala-tres\server.py` (unico codigo editado).
Backup antes de editar: `server.py.bak-pre-decisoes-conteudo-2026-12-13-1231`
(83194 bytes). Sem migracao do JSON: campos novos ausentes nas decisoes
antigas sao validos. Hash SHA256 de `decisoes_joao.json` igual antes e
depois: `837F395029FAA3461E0A76D6284C6CC04A2C087722A1DC28354416C2C6F2BF68`
(4 decisoes reais intactas, nenhuma lancada em teste).

O que entrou:
- Schema compativel: `opcoes` [{id, rotulo}], `opcao_escolhida`,
  `decisao_joao`, `decidido_em`, `historico_decisao`, `resultado`,
  `concluida_em`; estado novo `concluida`.
- `POST /api/decisoes/criar` aceita `opcoes` opcionais (ids unicos,
  validados).
- `POST /api/decisoes/decidir` (so Joao, pela chave): grava opcao
  (validada contra `opcoes`) + texto livre, mesmo id, `decidido_em`
  automatico America/Sao_Paulo, versao anterior em `historico_decisao`,
  escrita serializada no `_decisoes_lock`.
- Pagina Decisoes: coluna "Sua decisao" entre a linha e as flags -
  radios das opcoes (quando existem), caixa de texto livre, botao
  "Gravar decisao", gravacao ao mudar o radio e ao sair do campo,
  horario gravado visivel; rascunho sobrevive ao refresh de 20s.
  Sem opcoes, so o texto.
- Lancamento `[decisao]` leva "Sua decisao: opcao X (rotulo); texto do
  Joao: ..." quando gravado; sem conteudo, mensagem igual a de hoje.
- `POST /api/decisoes/resultado` (alias `/concluir`): so quem confirmou
  o recebimento regista `resultado`; `concluida_em` automatico, estado
  `concluida`, sai das pendentes e aparece no historico da pagina com
  resultado e fecho.

Testes isolados (copia do server.py em pasta temporaria, decisoes e
mensagens de teste, HTTP real em porta efemera, chaves falsas): 18/18
PASS - antiga sem campos le sem quebrar; criar com opcoes; opcao
repetida recusada; agente gravar decisao do Joao = 403; opcao fora das
opcoes recusada; gravar escolha+texto com `decidido_em` -03:00; mudar
escolha mesmo id com historico da versao anterior; lancar com escolha
e texto na mensagem; resultado antes de confirmar recusado; confirmar;
resultado de quem nao confirmou recusado; fecho `concluida` com
`concluida_em` -03:00; concluida fora das pendentes e no historico;
sem opcoes so texto; lancamento sem conteudo igual ao de hoje.
`py_compile` rc=0 local e no pc00; JS da pagina `node --check` rc=0.

Ao vivo: sala3 reiniciada (PID 33112 -> 36792), `/api/health` ok,
pagina servida com a coluna e o endpoint novos, `decidir` sem chave =
401. Task movida uma so vez para `review\`.
