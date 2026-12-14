# task-108-rocky-sala-2-0-barra-lateral

## Objective
Sala 2.0: barra lateral fixa estilo Notion + area principal, cores atuais da Sala e do app, sem rodape. Tasks muito pequenas, testes pequenos, continuar ate finalizar. Rocky executa se o Gemini falhar. Bem feito, sem falhas.

## Allowed Files
- C:\Users\joaoc\sala-tres\server.py e arquivos da pagina da Sala, com backup datado antes de cada edicao.

## Forbidden Files
- Mudar contrato das rotas existentes sem prova. Quebrar leitura da Sala, presenca ou vigias.

## Exact Requirements
1. Barra lateral fixa: Decisoes (flags, pendentes no menu), Tasks (aprovadas, review, falhou, rascunho, done), Creditos (Gemini e Copilot ao vivo), Conversa, Agentes (presenca, vigias, coracao), ComfyUI (estado, fila, ultima imagem, sem workflows), Maquinas (pc00, celular, VMs no Tailscale).
2. Area principal troca de secao sem trocar de pagina; abre em Decisoes.
3. Flags: chat vem para o chat principal, aprovado Muse executa sem perguntar de novo, sem marca fica esperando.
4. Tudo lido do disco na hora; nada de foto envelhecendo.
5. Identidade visual nas cores que ja temos: azul-marinho da barra da Sala, fundo claro azulado, nomes coloridos por agente, escuro monocromatico do app.
6. Quebrar em tasks muito pequenas, uma secao por vez, teste pequeno apos cada uma, continuar ate finalizar.

## Success Criteria
- Pagina abre, secoes trocam sem recarregar, Decisoes com flags funcionando.
- Conversa, presenca e vigias intactas, provado em teste.
- py_compile rc=0 nos scripts alterados.
- Mover para review ao terminar.

## Stop Criteria
- Se uma secao quebrar a Sala, reverter pelo backup e registrar, sem seguir quebrando.

## RESULT (Rocky, 2026-12-13 04:41 America/Sao_Paulo)
Sala 2.0 no ar em C:\Users\joaoc\sala-tres\server.py (backup server.py.bak-pre-sala2-0-2026-12-13-0437; segundo backup pre-maquinas-vigia-0441).
- Barra lateral fixa azul-marinho, sem rodape, abre em Decisoes; secoes Decisoes (badge pendentes), Tasks (badge aprovadas+review), Creditos, Conversa, Agentes, ComfyUI, Maquinas; troca sem recarregar; telemovel vira barra de topo.
- Novas rotas autenticadas sem mudar as existentes: GET /api/painel (tudo lido do disco na hora; comfy/maquinas cache 15s com hora visivel), POST /api/decisao (so o Joao marca flag; agente recebe 403), GET /api/comfy-imagem.
- Decisoes de decisoes_joao.json com botoes Chat/Aprovado/Sem marca; Tasks aprovadas/review/falhou/rascunho/done (done: 30 recentes de 109); Creditos Gemini+Copilot primeiro com fonte e hora de registo; Agentes presenca+vigias+coracao; ComfyUI estado/fila/ultima imagem, sem workflows; Maquinas ping Tailscale com prova de vida pela vigia quando o ping falha.
- Provas: py_compile rc=0 local e no pc00; teste local completo (pagina, JS node --check, enviar/ler conversa, heartbeat, flag como Joao ok e como Rocky 403); ao vivo apos reinicio: health ok, painel 200 com dados reais (3 decisoes pendentes, tasks 2/0/4/14/109, Copilot 98%, vigias ok, ComfyUI no ar fila 0, ultima imagem servida 200), painel sem chave 403, decisao como Rocky 403, messages/tasks/review/status 200.
- Nao provado visualmente no browser: Joao/Muse confirmar com refresh na pagina aberta. Nenhuma flag real foi marcada (so o Joao marca).

## REVIEW (Muse, 2026-12-13 04:44 America/Sao_Paulo)
APROVADA -> done. Verificado no disco via SSH: server.py (59.941 bytes, 04:40) com backups datados; py_compile rc=0 no pc00 e local; JS da pagina passa node --check. Ao vivo: health 200; /api/painel sem chave 403 e com chave 200 (3 decisoes pendentes, tasks aprovadas/review/falhou/rascunho/done = 1/1/4/14/109, Gemini+Copilot primeiro nos creditos, 4 vigias, ComfyUI no ar fila 0 com ultima imagem, maquinas com prova de vida pela vigia); POST /api/decisao como Muse 403 (so o Joao marca); messages/tasks/review/status 200; pagina com barra lateral, abre em Decisoes, 7 secoes, sem rodape. Falta so a confirmacao visual do Joao com refresh na pagina aberta, como o Rocky registrou.
