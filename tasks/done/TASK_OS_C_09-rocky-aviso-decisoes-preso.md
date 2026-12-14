# TASK_OS_C_09 — Rocky — aviso preso na página de Decisões

Estado: aprovada pelo João em 2026-12-14 09:24 (America/Sao_Paulo), em execução.

## Objective
Limpar o aviso "Não deu para ler as decisões." quando uma leitura seguinte de
`/api/decisoes` der certo, para o banner amarelo não ficar preso mentindo.

## Allowed Files
- `C:\Users\joaoc\sala-tres\server.py` (só `loadDecisoes()`)
- Cópia local `~/workspace/sala-tres/server.py` (sincronizar a partir do pc00)

## Forbidden Files
- Qualquer outro arquivo; decisões reais e Quadro intactos.

## Exact Requirements
1. Backup datado de `server.py` no pc00 antes de editar.
2. No sucesso de `loadDecisoes()`, chamar `avisoDecisoes('')` junto de
   `renderDecisoes(...)`. Conferir que gravar/lançar/ponte põem o aviso deles
   depois do `await loadDecisoes()` — aviso legítimo não pode ser apagado.
3. Base é o arquivo do pc00 (cópia local velha não sobrescreve nada);
   conferir hash antes e sincronizar a cópia local no fim.
4. `py_compile` rc=0, sintaxe do JS servido conferida, reiniciar a sala via
   WMI/`restart_sala.ps1`, health 200 e página servida com a correção.

## Success Criteria
- Diff de uma linha em `loadDecisoes()`; hash igual pc00/local.
- Health 200 após reinício; página servida contém a limpeza do aviso.

## Stop Criteria
- Hash do pc00 mudou desde a leitura (edição paralela): parar e reportar.
- Health não voltar: restaurar backup e reportar o erro exato.

## RESULT — 2026-12-14 09:27 (America/Sao_Paulo)
status: OK, em review para a Muse.

- Backup datado antes: `server.py.bak-pre-osc09-20261214-0925` no pc00.
- Base conferida: md5 do pc00 `6c5c81f5...` igual ao lido; cópia local estava
  velha (`8d268558...`) e foi sincronizada a partir do pc00, sem sobrescrever.
- Correção de uma linha em `loadDecisoes()` (linha 1731): `avisoDecisoes('');`
  antes de `renderDecisoes(...)`. Gravar/lançar/ponte põem o aviso deles depois
  do `await loadDecisoes()` (linhas 1698/1724/1750) — aviso legítimo intacto.
- Provas: `py_compile` rc=0 local e no pc00; JS extraído `node --check` rc=0;
  md5 novo `087776bbe1ab562d6b420dac9ccbb120` igual pc00/local.
- Sala reiniciada via `restart_sala.ps1` (pid novo 13508); `/api/health` 200;
  página servida contém `avisoDecisoes('');`.
- Quem estiver com a página aberta precisa recarregar uma vez.
