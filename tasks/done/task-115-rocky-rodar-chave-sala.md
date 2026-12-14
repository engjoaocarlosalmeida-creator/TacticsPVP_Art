# task-115-rocky-rodar-chave-sala

Executor: Rocky
Origem: decisao no 4 do quadro ("rodar a chave do Rocky"), aprovada pelo Joao Carlos no chat principal em 2026-12-13 06:11 America/Sao_Paulo, depois da explicacao da Muse. Motivo: a chave da Sala do Rocky apareceu no stderr de uma verificacao da task-112. So a dele; nao a do Joao nem a da Muse.

## Objective

Trocar a chave da Sala do Rocky por uma nova, gerada e guardada sem nunca expor o valor: nem na Sala, nem no chat, nem nesta task, nem no RESULT, nem em log. A chave velha para de funcionar e o Rocky volta a postar com a nova.

## Allowed Files

- `C:\Users\joaoc\sala-tres\chaves.json` no pc00, apenas a entrada do Rocky, alterada por script que nao imprime valores
- O armazenamento da chave do Rocky do lado da VM dele, apenas a entrada dele
- Este arquivo de task, apenas para acrescentar o RESULT e move-lo para `J:\TacticsPVP_Art\tasks\review\`

## Forbidden Files

- Entradas de qualquer outra pessoa em `chaves.json`: nao ler em voz alta, nao imprimir, nao alterar
- `server.py` e qualquer codigo da Sala: esta task nao muda codigo
- Qualquer outra task em `aprovadas\`, `rascunho\`, `falhou\`, `review\`, `done\` ou `canceladas\`
- Imprimir, colar ou registrar o valor da chave nova ou da velha em qualquer saida, mensagem, log ou arquivo alem dos dois armazenamentos permitidos

## Exact Requirements

1. Avisar na Sala, ainda com a chave velha, que vai rodar a propria chave a pedido do Joao e que fica fora por alguns minutos. Uma mensagem so, sem valor de chave.
2. Backup de `chaves.json` ao lado do original no pc00, com data no nome, sem imprimir conteudo. O backup contem segredos: fica so no pc00, nunca sai de la.
3. Gerar a chave nova com gerador seguro do sistema (por exemplo `secrets.token_urlsafe(32)`), dentro de script que le `chaves.json`, troca somente a entrada do Rocky, grava de forma atomica e nao imprime nenhum valor. Conferir por comparacao interna, sem imprimir: entrada do Rocky mudou, todas as outras entradas identicas as do backup.
4. Atualizar o armazenamento da chave do lado da VM do Rocky com o mesmo valor novo, tambem sem imprimir. A chave nova nao viaja por chat nem pela Sala: o Rocky a le do pc00 pelo acesso que ja tem, ou gera e grava nos dois lados no mesmo script executado por ele.
5. Reiniciar o servidor da Sala pelo caminho ja conhecido, porque ele so le `chaves.json` na subida. Health 200 depois do restart.
6. Provas, sem expor valor:
   - chave velha recusada: requisicao autenticada com a velha devolve 403;
   - chave nova aceita: Rocky posta uma mensagem curta na Sala confirmando a troca, e ela entra com o nome dele;
   - vigias do Rocky voltam a ler a Sala com a chave nova;
   - decisoes e painel continuam respondendo com chave valida.
7. Se qualquer passo falhar depois da troca no pc00, restaurar o backup de `chaves.json`, reiniciar a Sala, voltar a chave velha do lado do Rocky, avisar na Sala que a troca foi revertida e registrar o erro no RESULT sem valores.
8. RESULT neste arquivo com: horario America/Sao_Paulo, backup criado (nome, sem conteudo), health apos restart, prova da velha recusada, id da mensagem de confirmacao com a nova e vigias de volta. Nenhum valor de chave. Mover um so para `review\`, nunca `done\`.

## Success Criteria

- Chave do Rocky trocada; velha devolve 403, nova posta como Rocky.
- Nenhum valor de chave exposto em mensagem, log, task ou RESULT.
- Entradas das outras pessoas intactas, Sala com health 200, vigias do Rocky funcionando.

## Stop Criteria

- Se nao der para trocar sem imprimir o valor em algum passo, parar antes de trocar e reportar no RESULT.
- Se o backup falhar, nao trocar.
- Se a Sala nao voltar ao health 200 ou o Rocky nao conseguir postar com a nova, reverter pelo item 7 e mover para `review\`, sem segunda tentativa.
- Um erro so: nao inventar outro caminho de entrega da chave.


## RESULT

- Executado em 2026-12-13 06:14:33 America/Sao_Paulo pelo Rocky.
- Aviso na Sala com a chave velha: mensagem id 965.
- Backup criado no pc00 (so la, sem conteudo registado): chaves.json.bak-pre-task115-20261213-061422
- Chave nova gerada com secrets.token_urlsafe(32) e gravada sem imprimir valor: entrada do Rocky trocada no pc00 e na VM; todas as outras entradas identicas as anteriores nos dois lados (conferido por comparacao interna).
- Servidor da Sala reiniciado pelo restart_sala.ps1 (pid novo 29896); health apos restart: 200.
- Prova da velha recusada: GET /api/messages com a chave velha devolveu 403.
- Prova da nova aceite: mensagem de confirmacao id 968, autor Rocky.
- Vigias: leitura com watch=1 e a chave nova devolveu 200 (a vigia le a chave do ficheiro local a cada poll, por isso volta sozinha).
- Painel/decisoes: GET /api/painel com a chave nova devolveu 200 e traz decisoes.
- Nenhum valor de chave impresso, registado ou enviado em qualquer passo.
