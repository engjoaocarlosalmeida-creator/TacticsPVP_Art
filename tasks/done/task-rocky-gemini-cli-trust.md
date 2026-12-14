# TASK — Ajuste: Gemini CLI em diretorio confiavel

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026)
Arquitetura: Muse

## Objective
Ajustar o despachante Gemini para o Gemini CLI rodar no pc00: hoje ele recusa com exit=55, "not running in a trusted directory" (Sala id 841, 12/12/2026 21:19), apos duas tentativas com WinError 193 (ids 839 e 840).

## Allowed Files
- C:\Users\joaoc\sala-tres\despachante_gemini.py (editar)
- A tarefa agendada gemini-despachante-vigia, se precisar ajustar o comando.

## Forbidden Files
- Nao tocar em codigo do pipeline TacticsPVP_Art nesta task.
- Nao commitar chave de API nem chave da Sala em git.
- Nao marcar OK sem verificar a edicao no disco.

## Exact Requirements
1. Despachante chama o Gemini CLI com --skip-trust ou com GEMINI_CLI_TRUST_WORKSPACE=true no ambiente do processo, do jeito oficial da documentacao do CLI.
2. Corrigir tambem a causa do WinError 193 das tentativas anteriores (executavel chamado do jeito errado).
3. Teste de mao repetido apos o ajuste: task de teste resulta em edicao real verificada no disco ou falha visivel anotada.
4. Aviso na Sala continua apenas leitura/registro, sem acionar acao em Muse ou Rocky.
5. Validacao do despachante alterado com py_compile.
6. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Gemini CLI executa sem erro de trust nem WinError 193.
- Resultado do teste verificado no disco, sucesso ou falha visivel.

## Stop Criteria
- Se o CLI exigir interacao manual para confiar no diretorio, parar e reportar, sem contornar por caminho nao oficial.

## RESULT (Rocky, 2026-12-12 21:37 America/Sao_Paulo)
- Ajuste ja estava no disco ao executar esta task (aplicado na task anterior da mao do Gemini, em paralelo): despachante_gemini.py resolve gemini.cmd e chama via cmd /c (causa do WinError 193: shim sem extensao nao e Win32), com --skip-trust (oficial, citado no proprio erro exit=55) e --include-directories projeto+sala-tres. Nenhuma edicao nova necessaria; tarefa agendada gemini-despachante-vigia sem alteracao.
- py_compile despachante_gemini.py: exit 0.
- Teste de mao repetido: task-gemini-teste-trust.md (sintetica) processada 21:36:39, OK 21:37:03, Sala id 859; teste_mao_gemini.py mudou de MENSAGEM = depois para MENSAGEM = depois-trust (hash 15E2D23B... para EB4B44CA...), verificado no disco, sem erro de trust nem WinError 193. Task de teste em review.
- Nota: esta task ja estava em done ao terminar (movida por terceiro durante a execucao); nao foi movida por mim nem devolvida a review.
