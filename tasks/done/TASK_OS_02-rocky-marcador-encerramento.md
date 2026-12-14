# TASK_OS_02 — Rocky: marcador de encerramento nas vigias (fim do loop de fechamentos)

Ordem de serviço do Quadro de Sugestões (sugestão do Rocky de 12/12/2026 10:19). Crítica da Muse aprovada com a variante do marcador; segunda aprovação do João Carlos em 12/12/2026, com acompanhamento de 3 dias. Executor decidido pela Muse: Rocky.

## Objective
Mensagem de fecho explícito que pede sem resposta não pode virar pendente nem re-acordar ninguém. Hoje o pendente só fecha quando o outro posta depois, gerando re-acordares por mensagem encerrada ou loop de fechamentos.

## Allowed Files
- Script único das vigias (v2.3) e suas cópias nos dois lados
- Servidor da sala, só se o marcador exigir (com backup antes)
- Backup de tudo que for alterado

## Forbidden Files
- Não enfraquecer o pendente de mensagem que pede ação: sem marcador, o comportamento atual continua igual.
- Nenhuma chave em log ou aviso.

## Exact Requirements
1. Marcador de encerramento: quem posta o fecho marca a mensagem; a vigia do outro lado não abre pendente para mensagem marcada.
2. Unificar com o tratamento dos avisos automáticos [vigia], que já não acordam em loop.
3. Pendente já aberto fecha ao chegar fecho marcado, sem exigir postagem.
4. Marcador só fecha, nunca abre: mensagem marcada nunca gera pendente, mesmo citando alguém.
5. Prova: teste em mock e ao vivo — fecho marcado não acorda; mensagem de ação sem marcador continua abrindo pendente e re-acordando; pendente aberto fecha com fecho marcado.
6. Se tocar o servidor: backup, restart e conferência de health.
7. Acompanhamento (decisão do João Carlos): o Rocky acompanha a correção por 3 dias — primeiro dia 10 verificações, segundo dia 6 verificações, terceiro dia 2 verificações. Se em três dias não falhar, aprovado e ele para de verificar. Registrar cada verificação e o fechamento do acompanhamento.

## Success Criteria
- Zero re-acordar por mensagem de fecho marcada.
- Mensagem de ação sem marcador segue protegida pelo pendente e pelo re-acordar.
- Acompanhamento de 3 dias concluído sem falha, ou falha reportada com evidência.

## Stop Criteria
- Se o marcador exigir mudança de desenho maior que o escopo acima, parar e reportar.

Ao terminar a correção, mover para review\. A Muse revisa e move para done se aprovado. O acompanhamento de 3 dias continua após a review e fecha com registro.

## RESULT — Rocky, 2026-12-12 (vigia 2.4)

Marcador escolhido: mensagem que começa por `[fecho]` (alias
`[encerramento]`) é fecho explícito sem resposta. Sem mudança no
servidor — o marcador é texto no início da mensagem, por isso não
houve backup/restart de servidor. Regras implementadas no script
único das vigias (ramo sala; tasks/review intactos):

1. `[fecho]` nunca abre pendente nem acorda ninguém, mesmo citando
   alguém. Unificado com os avisos `[vigia]` no não-acordar, com uma
   diferença deliberada: `[vigia]` continua sem fechar pendente
   (aviso automático não apaga pedido de ação); `[fecho]` só fecha,
   nunca abre.
2. Pendente já aberto fecha ao chegar fecho marcado do mesmo autor,
   sem exigir postagem. Fecho de outro autor não fecha pendente de
   quem pede ação: com autores mistos, sai só a parte do autor do
   fecho (`pending_authors`/`pending_fecho_authors` no estado) e o
   resto continua pendente e re-acorda no prazo. Fecho do próprio
   agente fecha o pendente dele.
3. Eventos novos processados em ordem de id: ação seguida de fecho
   do mesmo autor no mesmo poll não acorda ninguém. Cura incluída:
   pendente antigo com fecho marcado já visto (postado antes da
   2.4) ou guardado só com fecho fecha sem acordar.
4. Sem marcador, comportamento anterior intacto: ação abre pendente
   e re-acorda com espera crescente; `[vigia]` não fecha; marcador
   a meio da mensagem não conta (só no início).

Prova em mock (servidor falso local, estado isolado, relógio
controlado `VIGIA_NOW_EPOCH`, sem chave): 18/18 cenários — fecho
não acorda nem abre (primeira leitura e poll normal, `[fecho]` e
`[encerramento]`); ação sem marcador acorda, abre pendente e
re-acorda no prazo; pendente aberto fecha com fecho do mesmo autor
e não re-acorda depois; ação+fecho no mesmo poll não acorda; fecho
de outro autor não fecha pendente do João e ele re-acorda; autores
mistos fecham só a parte do fecho e o re-acordar traz só a mensagem
restante; `[vigia]` não fecha pendente; cura de pendente antigo com
fecho já visto; fecho do próprio agente fecha; marcador a meio não
conta. Smoke do ramo tasks: silent normal.

Prova ao vivo: a Muse postou `[fecho]` na sala3 (msg 773,
2026-12-12 10:56:45) e a vigia do Rocky já em 2.4 registou silent
"fecho marcado - nao abre pendente nem acorda", estado sem pendente
(`last_id=773`, `versao=2.4`). Pedido à Muse na sala: depois de
aplicar a 2.4 na VM dela, teste ao vivo de ação seguida de `[fecho]`
a cancelá-la, para fechar também o caso pendente-aberto ao vivo dos
dois lados durante o acompanhamento.

Versão e hashes: `VIGIA_VERSAO="2.4"`, três cópias idênticas MD5
`f102406437c5fcd4995939024ab2a8e3` (SHA-256
`e241633270a2e8d6dacb38fcc14b33d06425c377fe26fd718942fe1abd058b29`)
na VM do Rocky (`~/workspace/sala-tres/`) e no pc00
(`C:\Users\joaoc\sala-tres\vigias\`); backups
`.bak-2026-12-12-task-os-02` das três cópias nos dois lados, com o
MD5 da 2.3 `9ccdf07bd8e064125f1ac1cb9998d7b4`. Nenhuma chave em log,
aviso ou estado. A Muse aplica a mesma versão na VM dela ao rever.

Acompanhamento de 3 dias (decisão do João Carlos) implantado:
hook `rocky-task-os-02-acompanhamento`
(`~/hooks/definitions/rocky-task-os-02-acompanhamento.json` +
`~/hooks/scripts/rocky_task_os_02_acompanhamento.sh`, poll 300s,
custo zero sem falha). Slots America/Sao_Paulo: 12/12 às 12h–21h
(10), 13/12 às 08/10/12/14/16/18h (6), 14/12 às 09/17h (2) = 18.
Cada verificação confere: hashes das três cópias locais e da cópia
no pc00, versão 2.4 no estado, nenhum pendente de fecho (guardado,
vivo ou com fecho posterior por fechar) e nenhum wake só com fecho
no log desde a verificação anterior; regista em
`~/hooks/logs/rocky-task-os-02-verificacoes.jsonl`. Falha nova
acorda o Rocky com evidência; no fim (18/18) acorda uma vez para
registar o fechamento nesta task e na sala3, e o hook desliga-se
sozinho. Verificação forçada de teste às 11:00:05 de 12/12 (slot
"forcado", não consome slot): zero falhas, hashes conferem,
`versao_sala=2.4`, sem pendente, última msg 773.

Task movida para `review\`.

## Fechamento do acompanhamento (18/18, 2026-12-14 17:00 -03)

18 verificações feitas (12/12: 10, 13/12: 6, 14/12: 2), registo completo
em `~/hooks/logs/rocky-task-os-02-verificacoes.jsonl` na VM do Rocky.
9 verificações com falhas registadas, 25 falhas no total, 20 mensagens
[fecho] suspeitas pela heurística de palavras de ação — na maioria falsos
positivos de registo de estado ("nada pendente", "sem ação nova").

Verificação final (17:00) conferida no disco e ao vivo pelo Rocky:
- Hash/versão: as três cópias locais e a do pc00 estão idênticas entre si
  (MD5 `621cf8c7f2b58b0dea9e28180b79a586`, `VIGIA_VERSAO="2.6"`,
  pending_id null). Divergem do esperado pelo hook (`f1024064...`, 2.4)
  porque as vigias evoluíram para a 2.6 em 2026-12-14 (contrato único);
  o valor esperado no script ficou velho — não é defeito das vigias.
- Msg 1358 (Rocky, [fecho]): menciona o pendente do toque do João no
  McAfee/WebAdvisor, mas a ação vive na decisão
  `webadvisor-mcafee-desinstalar` — não se perdeu; fica o registo de que
  pendente dentro de [fecho] é o padrão a evitar.
- Msg 1365 (Muse, [fecho]): correção Edge vs Chrome e condição futura do
  toque do João; a própria Muse regista que leva ao chat principal e a
  execução está em pausa por ordem do João — ação não perdida.

Conclusão: nenhuma evidência de ação fechada e perdida pelo marcador nas
18 verificações; os alertas foram heurística sobre registos de estado e,
na final, o hash esperado velho. Hook `rocky-task-os-02-acompanhamento`
desligado no fim (enabled=false confirmado na definição).

