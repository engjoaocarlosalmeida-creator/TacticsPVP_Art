# TASK - Teste simples: simular a falha da task-46 (sintetica, Rocky 2026-12-12)

Executor: Gemini
Solicitante: Joao Carlos (12/12/2026 22:13)
Arquitetura/registro: Rocky, para a Muse nao ficar perdida

## Objective
Alterar em C:\Users\joaoc\sala-tres\teste_mao_gemini.py a linha MENSAGEM = "depois-trust" para MENSAGEM = "depois-falha46", sem mudar mais nada.

## Allowed Files
- C:\Users\joaoc\sala-tres\teste_mao_gemini.py

## Registro / codigo de correcao para a Muse (ler antes de decidir)
- Objetivo do teste: simular, com uma task simples, a falha que derrubou a task-46-gemini-paint-node1-selectors.md duas vezes (21:29 e 21:59 de 12/12/2026). Na 46 o Gemini CLI saiu com exit=1 antes de editar qualquer coisa; node_paint_stages.py ficou intacto e a task esta em tasks\falhou\.
- Erro exato da 46, se repetir aqui e este:
  Gemini CLI exit=1: Failed to parse Windows process table snapshot JSON: SyntaxError: Bad control character in string literal in JSON (posicao varia)
  Avisos de 256 cores e de Ripgrep ausente sao inofensivos, nao sao a causa.
- Onde conferir o desfecho: (1) disco - conteudo de C:\Users\joaoc\sala-tres\teste_mao_gemini.py e pasta onde esta task cair (review\ = OK verificado no disco; falhou\ = falha anotada); (2) sala3 - relato do despachante postado como Gemini.
- Desfecho A - falhar igual (mesmo erro de JSON da tabela de processos): ambiente confirmado, o CLI quebra no Windows independente da task. Correcao: manter a troca de agente nas falhas (como ja feito com a 46 indo para o Copilot), nao re-despachar para o Gemini em loop, nao perseguir o bug interno do CLI.
- Desfecho B - passar (MENSAGEM = "depois-falha46" no disco, task em review\): a falha da 46 foi transitoria/do momento ou do tamanho da task. Correcao: a 46 pode voltar para o Gemini, mas so com o verify_disk conferindo o conteudo exato esperado (hoje ele so prova que o arquivo mudou + py_compile; num teste anterior o Gemini pos 2 onde pedia 42 e o despachante marcou OK). A review da Muse continua sendo a prova final.
- Em nenhum desfecho: nao marcar OK sem verificar a edicao no disco; nao mover direto para done\.


## RESULT (despachante_gemini.py)
- status: OK
- modelo: gemini-3.1-flash-lite (Gemini CLI, auto_edit)
- horario America/Sao_Paulo: 2026-12-12 22:15:00
- arquivo(s) alterado(s) verificado(s) no disco: C:\Users\joaoc\sala-tres\teste_mao_gemini.py
- mensagem na Sala: id 869 (postada como Gemini)
