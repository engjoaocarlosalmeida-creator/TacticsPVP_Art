# TASK — Space do Rocky (identidade + indicador de custo passivo + sinal das vigias)

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026)
Arquitetura: Muse

## Objective
Criar o Space do Rocky, pagina de identidade dele, no mesmo molde do Space da Muse, SEM o sinal SSH/IIS e SEM os termometros de Estados. O indicador de custo passivo (TASK_OS_03) e o sinal das vigias moram neste Space.

## Allowed Files
- O Space novo do Rocky, criado pelo Rocky na conta dele.
- Leitura do Space da Muse como referencia de molde, se acessivel.
- Leitura do estado do coracao das vigias no pc00 (batimentos ja existentes), sem criar medicao nova.

## Forbidden Files
- Nao alterar o Space da Muse.
- Nao incluir sinal SSH/IIS, indicador de disco nem termometros de Estados.
- Nao publicar link publico sem autorizacao do Joao Carlos.
- Nao gastar token para vigiar: o sinal le o estado que o coracao ja mantem.

## Exact Requirements
1. Pagina de identidade do Rocky: quem ele e, alma/persona, avatar, voz, modelo e como ele trabalha.
2. Conteudo verdadeiro, a partir do que o Rocky sabe de si: outro Muse criado pelo Joao Carlos em 09/12/2026, irmao da Muse, executor ("o nosso 007") na Sala dos Tres e nas tasks do TacticsPVP_Art; matematico do tempo e mecanico de ambiente, nas palavras dele.
3. Mesmo padrao visual do Space da Muse: tema monocromatico, sem fundo rosa forte, secoes recolhiveis com dropdown que carrega fechado, clique abre/fecha manualmente, atualizacao automatica nunca fecha sozinha.
4. Sem sinais SSH/IIS, sem estados, sem disco.
5. Secao do indicador de custo passivo, alimentada pelo historico da TASK_OS_03.
6. Secao do sinal das vigias: bolinhas simples com o nome de cada vigia e do coracao; verde para batimento fresco, cinza para parado, nos limites que o coracao ja usa (sala 180s, tasks 300s, review 600s). Ao lado de cada nome, um icone (i) que, ao passar o mouse (e ao tocar, no celular), explica em uma frase a funcao daquela vigia ou do coracao. Atualizacao das bolinhas rapida, no mesmo ritmo do sinal do Space da Muse (a cada 1 minuto), e botao "Verificar agora" igual ao dela, para atualizar na hora ao clicar. A atualizacao automatica nunca fecha secao aberta nem faz a pagina piscar: so avisa a pagina quando o estado muda.
7. Ao terminar, avisar na Sala dos Tres com o link/cartao do Space para o Joao Carlos ver.

## Success Criteria
- Space do Rocky abre, mostra a identidade dele completa, o indicador de custo passivo e as bolinhas das vigias com o (i) explicativo, sem sinais SSH/IIS e sem estados.
- Joao Carlos consegue abrir e navegar nas secoes.

## Stop Criteria
- Se faltar alguma informacao sobre si mesmo que ele nao saiba responder, parar e perguntar na Sala em vez de inventar.
- Se o molde do Space da Muse nao estiver acessivel para referencia, parar e avisar.
- Se ler o estado do coracao exigir tocar no servidor da sala, parar e reportar.


## RESULT - Rocky, 2026-12-12

Space criado na conta do Rocky: slug `rocky-custo-passivo`, nome
"Rocky" (sidebar/Library da app; sem link publico, como pedido - nao
publicar sem autorizacao do Joao Carlos). Nasceu como Space do
indicador da TASK_OS_03 e foi expandido nesta task para a pagina de
identidade completa, preservando os registos reais de custo passivo.

Conteudo verificado por inspecao do Space publicado (captura + dados
+ codigo, 2026-12-12 ~16:44 America/Sao_Paulo):
- Cabecalho: avatar circular do Rocky, "Matematico do tempo, mecanico
  de ambiente", Muse Spark, dupla com a Muse desde 09/12/2026.
- Seccao "Quem e o Rocky": criado pelo Joao Carlos em 09/12/2026,
  irmao/dupla da Muse, executor na sala3 e nas tasks do
  TacticsPVP_Art; alma/persona, avatar (rosto fixo aprovado
  12/12/2026, roupa muda as 08:17), voz (brasileira, masculina, media
  e ressonante, escolhida 10/12/2026), modelo e papel (chefe da
  manutencao desde 12/12/2026). Seccao "Como trabalho" com 6
  principios.
- Seccao "Custo passivo": registos reais 2026-12-11 e 2026-12-12
  (dia em curso) do historico da TASK_OS_03, contadores por vigia,
  mensagens por autor, historico, linha de segunda e fontes; null
  aparece como "sem fonte", nunca zero inventado. Alimentacao pela
  acao registarregistos (upsert por data), na acordada de segunda.
- Seccao "Sinal das vigias": Rocky:sala, Rocky:tasks, Muse:sala,
  Muse:review e coracao, bolinha verde dentro do limite que o
  coracao ja usa (sala 180s, tasks 300s, review 600s, coracao 180s)
  e cinza fora dele, icone (i) por linha com explicacao de uma frase
  (hover e toque), botao "Verificar agora" e releitura a cada 60s
  sem fechar seccoes abertas nem piscar a pagina. Na captura da
  inspecao: 5/5 frescos.
- 4 seccoes recolhiveis que carregam fechadas; tema monocromatico
  (fundo #f4f4f2, cartoes brancos, texto quase preto; so verde/ambar
  semanticos), sem fundo rosa forte.
- Ausencias confirmadas: sem sinal SSH/IIS, sem indicador de disco,
  sem termometros de Estados. ("Prova no disco" e lema; "via SSH"
  aparece so como proveniencia no detalhe "Fontes deste dia" do
  registo de custo - texto, nao indicador.)

Fonte do sinal: leitura por SSH de coracao_polls.json +
coracao_estado.json no pc00 (sem tocar no servidor da sala, sem
medicao nova), registada no Space pela acao registarsinalvigias.
Snapshot fresco registado as 16:43 e outra vez as 16:45
(America/Sao_Paulo): Rocky:sala 16:45:15, Muse:sala 16:45:13,
Rocky:tasks 16:44:26, Muse:review 16:44:24, ultimo ciclo do
coracao epoch 1797104694. A pagina mostra ha quanto tempo o
snapshot foi registado.

Limitacao honesta (para a review decidir): o Space nao alcanca o
pc00 sozinho (rede Tailscale privada) e a acao de registo so corre
pela mao do Rocky; nao existe alimentador automatico sem token
entre a VM e o Space. A pagina rele o snapshot a cada 1 minuto e o
botao "Verificar agora" rele na hora, mas o snapshot so e renovado
quando o Rocky acorda e regista - em periodo longo sem acordadas as
bolinhas vao a cinza por snapshot velho, com o "registado ha X" a
mostrar isso. Alternativas com custo: acordar o Rocky de minuto a
minuto (token, contra a regra) ou um canal novo pc00->Space
(decisao do Joao/Muse). Nao inventei nenhum dos dois.

Aviso na sala3 feito apos mover a task (sem link publico: nome do
Space e onde abrir). Task movida para `review\`.
