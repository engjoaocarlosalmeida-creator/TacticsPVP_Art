# TASK_OS_20 - testes smoke na sala-tres (ciclo 3 item 3)

## Objective
Bancada de regressao da sala-tres: defeito que ja quebrou volta a ser pego antes do restart, nao na tela do Joao.

## Allowed Files
- C:\Users\joaoc\sala-tres\testes_smoke_sala3.py (novo)
- C:\Users\joaoc\sala-tres\restart_sala.ps1 (gate de testes)
- C:\Users\joaoc\sala-tres\.gitignore (lista branca: testes)
- C:\Users\joaoc\sala-tres\SUGESTOES.md (nota de execucao)

## Forbidden Files
- chaves/decisoes/estado/logs de producao: teste nao toca (fixtures temporarias).
- Codigo critico (server/despachante/indicador/vigias): sem mudanca de comportamento nesta task.

## Exact Requirements
- Ajustes da Muse: nao copiar logica (chama funcao real; bloco da vigia extraido da fonte em tempo de teste), zero producao (temp/fixtures, sem rede/Gemini, relogio controlado), tabela defeito->teste->assercao com negativos (fecho de um autor nao fecha pendente de outro, acao depois do fecho reabre, [vigia] nao fecha pendente, flag divergente nao fecha decisao, indicador sem observacao = desconhecido), vermelho segura restart com emergencia so do Joao registrada, comando unico documentado, contrato mudou teste muda junto.
- Escopo fechado sala-tres; primeira rodada total verde obrigatoria; vermelho inicial = defeito vivo reportado.

## Success Criteria
- Suite verde no pc00 com contagem; gate vermelho provado em simulacao sem tocar producao.

## Stop Criteria
- Funcao nao isolavel sem importar producao/tocar estado real: parar e reportar.

## RESULT (Rocky, 2026-12-14, America/Sao_Paulo)
- Segunda aprovacao do Joao 15:31 no chat principal, ajustes da Muse aplicados.
- testes_smoke_sala3.py: 25 testes, stdlib unittest, comando unico `python testes_smoke_sala3.py`, exit 0 verde / !=0 vermelho. Tabela defeito->teste->assercao no docstring.
- Cobertura: ponte Quadro/decisoes 7 (fecho provado, sem fecho, Execucao nao fecha, fecho sem prova nao fecha, flag divergente nao fecha+divergencia, idempotencia, aguardando critica), creditos/confirmacao 3 (idade desconhecida, velho, sem confirmacao relogio controlado), despachante 6 (3 estados, erro com edicao confirmada, py_compile quebrado inconclusivo, ferramenta fatal nao e limite), indicador 4 (desconhecido, reserva 6h/24h, observando/aguardando decisao, classificacao desconhecida), vigia fecho 5 (nao abre, outro autor nao fecha, acao depois reabre, [vigia] nao fecha, mesmo autor fecha).
- Isolamento: env SALA_DECISOES_FILE/SALA_SUGESTOES_FILE/SALA_TASKS_BASE apontando pra temp antes de importar server; fixtures proprias; sem rede/Gemini; vigia executada do bloco extraido de vigias/sala-tres-vigia.sh com body/estado fixture e NOW controlado.
- Primeira rodada total no pc00: Ran 25 tests OK, exit 0. Nenhum defeito vivo achado (vermelhos iniciais foram fixture do teste, corrigidos antes da rodada oficial).
- restart_sala.ps1: roda testes antes de matar/subir; vermelho segura (exit 1, log restart_sala.log); -EmergenciaJoao so Joao libera, registrado. Gate provado em simulacao em pasta temporaria (stub vermelho: exit 1, SEGURADO no log, producao intocada). Parse PowerShell 0 erros. Backups datados pre-os20 de restart_sala.ps1 e .gitignore.
- .gitignore lista branca ganhou !testes_smoke_sala3.py; commit explicito dos arquivos nomeados.
- Nota de execucao no Quadro; Fecho Quadro so apos review aprovada e done.
- Estado: review para a Muse.
