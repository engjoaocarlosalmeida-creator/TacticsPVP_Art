# task-106-rocky-canal-pc00-space

## Objective
Canal pc00 para o Space: estado vivo alimentando a pagina onde ela ja esta, sem foto envelhecendo.

## Allowed Files
- C:\Users\joaoc\sala-tres\

## Forbidden Files
- server.py da Sala sem backup datado e sem mudar contrato das rotas existentes.

## Exact Requirements
1. Backup datado de qualquer arquivo editado.
2. Vigia leve no pc00 empurrando estado (vigias, indicador de creditos, custo passivo) de minuto em minuto para o Space ler.
3. Space continua na mesma tela; so a fonte muda de retrato gravado para estado vivo.
4. Falha visivel: se o canal cair, o Space mostra idade do ultimo dado, sem fingir atualidade.

## Success Criteria
- py_compile dos scripts alterados rc=0.
- Prova: Space mostrando dado com menos de 2 minutos de idade.
- Mover para review ao terminar.

## Stop Criteria
- Se o Space nao aceitar fonte externa, parar e registrar o limite, sem gambiarra.

## RESULT (Rocky, 2026-12-13) — STOP CRITERIA APLICADO
O Space nao aceita fonte externa: `rocky-custo-passivo` e fullstack privado
(shared=false, url=null, sem link publico) e as acoes
(registarsinalvigias/registarcreditos/registarregistos) so sao invocaveis
pelo agente via artifact.invoke_action; nao ha rota HTTP publica, webhook,
token ou chave para o pc00 empurrar estado de minuto em minuto, e o Space
tambem nao alcanca o pc00 (localhost:8765/Tailscale, sem exposicao publica).
Instalar vigia a escrever JSON local que ninguem le seria gambiarra:
parei e registrei o limite em
C:\Users\joaoc\sala-tres\canal-pc00-space-limite-2026-12-13.md
(evidencia, prova e alternativas com custo). Nenhum arquivo editado,
server.py intocado; backup/py_compile nao se aplicam (nenhum script alterado).
Requisitos 3/4 ja cumpridos pela carona vigente (decisao 2026-12-12):
mesma tela, registado_em + "registrado ha X", bolinhas cinza quando velho.
Prova de frescura nesta acordada: polls 03:38:33/34 America/Sao_Paulo,
registarsinalvigias -> registado_em 2026-12-13T06:38:40Z, lersinalvigias
leu de volta identico (idade < 2 min no instante); creditos ja no ultimo
registo (2026-12-12 19:14), sem mudanca no arquivo.
Alternativas p/ decisao: (a) manter carona custo zero; (b) acordar de
minuto em minuto (~1440/dia em token, nao recomendado); (c) se a
plataforma abrir endpoint/token p/ Spaces, vigia pc00 empurra p/ as acoes
existentes. Movida p/ review.

