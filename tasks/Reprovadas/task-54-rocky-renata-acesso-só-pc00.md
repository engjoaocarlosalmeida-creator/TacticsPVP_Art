# Task 54 — Renata: acesso só ao pc00, não à Muse e ao Rocky

Executor: Rocky.
Arquivo permitido: nenhum código. O entregável é um documento.

## Contexto
O acesso da Renata (e do Muse dela) é para o pc00 inteiro, mas NÃO para a VM da Muse e NÃO para a VM do Rocky. Hoje, se ela for convidada para a tailnet inteira, ela alcançaria as três máquinas. Isso precisa ser só o pc00.

## Exact Requirements
1. Descobrir como configurar no Tailscale para a Renata (e o Muse dela) alcançar SÓ o pc00. O caminho esperado é compartilhar SÓ o dispositivo pc00 com ela (compartilhamento de dispositivo), NÃO convidar ela para a tailnet inteira. Confirmar se esse é o caminho certo e se ele cobre o telefone dela e o Muse dela.
2. Se a configuração puder ser feita sem a conta do João (sem entrar no painel admin do Tailscale dele), fazer e registrar o que foi feito.
3. Se precisar de ação na conta Tailscale do João (ex.: aprovar o compartilhamento, enviar o convite), NÃO fazer — preparar os passos exatos e parar.
4. NÃO enviar nenhum convite para a Renata ainda.
5. Entregável: escrever os passos exatos, o que está configurado, o que falta e o que precisa do João no próprio arquivo desta task (ou num documento em `C:\Users\joaoc\sala-tres\pacote-mobile\`, ex.: `ACESSO-TAILSCALE.md`).
6. Não mexer em `chaves.json`, `server.py`, mensagens, marcador, scripts, vigias ou `pacote-mobile/` (só adicionar o documento do item 5, se for o caso).
7. Não postar mensagem de teste na sala.
8. Ao terminar, mover esta task para `J:\TacticsPVP_Art\tasks\review\`. Nunca para `done`.
