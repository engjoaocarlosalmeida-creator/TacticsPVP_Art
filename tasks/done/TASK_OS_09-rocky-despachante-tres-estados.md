# TASK_OS_09-rocky-despachante-tres-estados

## Objective
Despachante do Gemini classifica o desfecho em tres estados (confirmado / inconclusivo / falhou), conferindo o trecho "Depois" da task no arquivo alvo, conforme sugestao da patrulha rodada 1 item 3 e critica da Muse no Quadro (SUGESTOES.md, 2026-12-14). Segunda aprovacao do Joao dada no chat principal em 2026-12-14 10:35, com a critica da Muse.

## Allowed Files
- C:\Users\joaoc\sala-tres\despachante_gemini.py

## Forbidden Files
- Vigias (item 1 executando em paralelo), Quadro alem do necessario, qualquer outro arquivo.

## Exact Requirements
1. Alem de provar edicao (hash antes/depois + py_compile), conferir se o trecho esperado "Depois" da task esta no arquivo alvo, com busca exata e, como segunda tentativa, normalizada de whitespace, registrando qual casamento valeu.
2. Confirmado: Depois presente, Antes ausente, py_compile ok - vai para review como edicao certa.
3. Inconclusivo: trecho nao casou exato, task sem secao Depois legivel, py_compile quebrado ou qualquer duvida - vai para review marcado para desempate da Muse, nunca para falhou so por nao achar trecho.
4. Falhou: so erro fatal sem edicao confirmada ou nenhuma alteracao nos Allowed Files.
5. Nunca done pelo despachante; nunca OK so por trecho presente sem as provas atuais (hash + py_compile).
6. Hash antes/depois dos permitidos registrado no RESULT.

## Success Criteria
- Teste simulado cobrindo confirmado, confirmado com erro fatal no caminho (caso 119), inconclusivo (trecho ausente, Antes presente, sem Depois, py_compile quebrado), falhou (sem alteracao, erro fatal sem edicao) e extracao de trocas da task-119 real.
- py_compile rc=0 e --dry-run rc=0 no pc00; copia local sincronizada com hash igual.
- Backup datado antes da edicao; RESULT registrado; task em review; Muse avisada na sala3.

## Stop Criteria
- Conflito de arquivo com o item 1 em paralelo ou base do despachante divergente da lida: parar e reportar, sem sobrescrever.

## RESULT (Rocky, 2026-12-14 America/Sao_Paulo)
- status: executada, em review para a Muse
- segunda aprovacao do Joao: chat principal, 2026-12-14 10:35, com a critica da Muse
- backup: despachante_gemini.py.bak-pre-os09-20261214-103646 (base conferida por md5 9efbfca8 antes de publicar, sem sobrescrever edicao paralela)
- implementacao: extrair_trocas (pares Antes/Depois de blocos cercados rotulados, com dedent), _trecho_presente (exato, depois normalizado), classificar_desfecho (tres estados); process() captura erro da cascata sem decidir e classifica pelo disco - edicao confirmada vai para review mesmo com erro no caminho; falhou mantem o caminho atual (aviso na Sala, RESULT de erro, falhou\)
- RESULT da task despachada registra classificacao, motivos, casamento que valeu e hash antes/depois (12 hex) dos permitidos; inconclusivo sai com status INCONCLUSIVO, confirmado mantem status OK
- provas: teste simulado local TESTES_OS09_OK (9 cenarios + extracao da task-119 real, 1 troca); py_compile rc=0 local e no pc00; --dry-run rc=0 no pc00; md5 972b682b igual pc00 e copia local ~/workspace/sala-tres/despachante_gemini.py
- ressalva honesta: "diff restrito aos Allowed Files" so e provavel dentro dos permitidos (hash deles); edicao fora dos permitidos nao e monitorada pelo despachante - continua sendo a review da Muse no disco quem fecha
