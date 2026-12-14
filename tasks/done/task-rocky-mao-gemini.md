# TASK — Mao para o Gemini: despachante aciona o Gemini CLI

Executor: Rocky
Solicitante: Joao Carlos (12/12/2026), aprovado
Arquitetura: Muse

## Objective
Corrigir o despachante Gemini: em vez de chamar a API pelada (texto entra, texto sai, sem mao no disco), acionar o Gemini CLI no pc00 passando a task, para ele ler e editar o arquivo permitido de verdade.

## Allowed Files
- C:\Users\joaoc\sala-tres\despachante_gemini.py (editar)
- A tarefa agendada gemini-despachante-vigia, se precisar ajustar o comando.

## Forbidden Files
- Nao tocar em codigo do pipeline TacticsPVP_Art nesta task.
- Nao commitar chave de API nem chave da Sala em git.
- Nao usar modelo de 20 requisicoes por dia: apenas Gemini 3.5 Flash Lite ou Gemini 3.1 Flash Lite (cota 500/dia).
- Nao marcar OK sem verificar a edicao no disco: se o arquivo permitido nao mudou, e falha visivel, nao sucesso.

## Exact Requirements
1. Despachante aciona o Gemini CLI no pc00 com o texto da task; o CLI le e edita apenas o arquivo do Allowed Files da task.
2. Aviso na Sala continua: post como Gemini ao terminar, apenas leitura/registro, sem acionar acao em Muse ou Rocky. Quem acorda a Muse continua sendo a vigia de review.
3. Verificacao antes do OK: arquivo permitido alterado no disco e py_compile quando for Python. Sem alteracao, status ERRO com aviso na Sala e task devolvida com erro anotado.
4. Falha visivel: erro de cota, CLI ausente ou resposta fora do escopo — task volta com erro anotado e aviso na Sala.
5. Validacao do despachante alterado com py_compile.
6. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Task gemini de codigo resulta em edicao real no arquivo permitido, verificada no disco.
- Aviso na Sala postado, sem duplicar o acordar da vigia.

## Stop Criteria
- Se o Gemini CLI nao estiver instalado ou nao aceitar a chave gratuita existente, parar e reportar o que falta, sem criar conta nem chave nova.

## RESULT (Rocky, 2026-12-12)
- Despachante corrigido: aciona Gemini CLI 0.72.1 (gemini.cmd via cmd /c, -m gemini-3.1-flash-lite, --approval-mode auto_edit, --skip-trust, --include-directories projeto+sala-tres) com o texto da task; prompt restringe edicao ao Allowed Files.
- Verificacao antes do OK: hash SHA256 do(s) arquivo(s) permitido(s) antes/depois + py_compile se Python; sem alteracao = ERRO visivel, aviso na Sala, task devolvida anotada para a raiz de tasks (fora de aprovadas, sem loop).
- Modelos aceitos somente gemini-3.5-flash-lite / gemini-3.1-flash-lite (500/dia); chave gratuita existente via GEMINI_API_KEY, nunca impressa.
- Backup: despachante_gemini.py.bak-pre-mao-2026-12-12. py_compile do despachante OK no pc00.
- Prova unitaria: verify_disk barrou arquivo intacto e aceitou arquivo alterado.
- Prova real: task-gemini-teste-mao2 editou C:\Users\joaoc\sala-tres\teste_mao_gemini.py de MENSAGEM = "antes" para "depois", OK verificado no disco, relato na Sala id 849, task de teste em review (removida apos a prova por ser sintetica). Falhas visiveis no caminho (shim .cmd, trusted directory, 429) foram anotadas e devolvidas, sem OK falso.
- Task-46 continua na raiz de tasks aguardando re-despacho apos review desta; nao foi re-despachada nesta task.
