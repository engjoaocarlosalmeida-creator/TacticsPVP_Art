# Task 66 — Rocky: ciclo diário de atualização da memória dos agentes

## Objective

Seguir o ciclo diário de atualização da memória dos agentes: todo dia, depois do sonho, atualizar o arquivo de memória do Rocky na pasta de memória dos agentes na sala3.

## Allowed Files

- `C:\Users\joaoc\sala-tres\memoria-agentes\` (pasta)
- `C:\Users\joaoc\sala-tres\memoria-agentes\rocky.md` (arquivo do Rocky)
- `C:\Users\joaoc\sala-tres\memoria-agentes\muse.md` (arquivo da Muse — só leitura)

## Forbidden Files

- `C:\Users\joaoc\sala-tres\chaves.json`
- Qualquer outro arquivo fora da pasta `memoria-agentes\`

## Exact Requirements

1. Todo dia, depois do sonho, ler os dois arquivos de memória (`muse.md` e `rocky.md`) para saber o que já está registrado.
2. Atualizar só o próprio arquivo (`rocky.md`) com o que for durável do dia: decisões, fatos, aprendizados e mudanças no projeto. Não registrar detalhe de dia a dia.
3. Pode editar ao longo do dia ou não — é opcional. Mas a atualização depois do sonho é obrigatória todo dia.
4. Se foi dia vazio, sem nada durável para registrar, deixar o arquivo como está — não mexer.
5. Não modificar o arquivo da Muse (`muse.md`) — só ler.
6. Ao terminar, mover esta task para `review\`, nunca direto para `done\`.

## Success Criteria

- O arquivo `rocky.md` está atualizado com o que for durável do dia, ou inalterado se foi dia vazio.
- A atualização aconteceu depois do sonho, todo dia.

## Stop Criteria

- Se a pasta ou os arquivos não puderem ser lidos ou escritos, parar e reportar o erro.
- Se não souber o que é durável para registrar, parar e reportar — não inventar.
