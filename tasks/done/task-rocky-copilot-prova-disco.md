# TASK — Correção: vigia do Copilot conferir edição no disco (igualar ao Gemini)

Executor: Rocky
Solicitante: João Carlos (12/12/2026)
Arquitetura: Muse

## Objective
Igualar o comportamento da vigia do Copilot ao do despachante do Gemini: antes de aceitar o "feito", conferir se o arquivo permitido da task realmente mudou no disco. Hoje o despachante do Gemini só marca OK com hash do arquivo permitido antes/depois + py_compile; sem alteração, ERRO visível e task para falhou\. A vigia do Copilot não confere edição — só manda para falhou\ se a task não chegar a review\. Buraco provado pela task-60: o Copilot encerrou 2x sem entregar e ninguém barrou na hora.

## Allowed Files
- C:\Users\joaoc\sala-tres\vigias\copilot-tasks-vigia.ps1 (editar)
- C:\Users\joaoc\sala-tres\despachante_gemini.py (somente leitura, referência da lógica de verificação)

## Forbidden Files
- Não tocar em código do pipeline TacticsPVP_Art nesta task.
- Não alterar o lançador sem console nem a tarefa agendada, salvo necessidade provada e registrada.
- Não marcar OK sem verificar a edição no disco.
- Não commitar chave de API nem chave da Sala em git.

## Exact Requirements
1. Backup do copilot-tasks-vigia.ps1 antes de editar, com sufixo datado.
2. Antes de rodar o Copilot, registrar hash e mtime dos arquivos permitidos declarados na task (Allowed Files).
3. Depois da execução, conferir hash/mtime: sem alteração em nenhum arquivo permitido = erro anotado na task + mover para falhou\, sem loop de re-execução.
4. Com alteração provada, fluxo normal: task segue para review\ para a Muse conferir o requisito.
5. Preservar: padrão de nome ^task-\d+-copilot-, lock, log, marcar como vista antes de rodar, lançador sem console e a lógica de esquecer task fora da fila (OS_C 2026-12-12).
6. Prova com teste simulado: execução sem edição tem que ser barrada e cair em falhou\ com erro anotado; execução com edição real tem que passar.
7. Parse do .ps1 válido (0 erros) e, se houver Python envolvido, py_compile com rc=0.
8. Ao terminar, mover esta task para review\, nunca direto para done\.

## Success Criteria
- Copilot que encerra sem editar é barrado na hora: erro anotado, task em falhou\, sem OK falso.
- Copilot que edita de verdade segue para review\ normalmente.
- Nada do comportamento atual da vigia quebra (nome, lock, log, esquecer fora da fila).

## Stop Criteria
- Se a task do Copilot não declarar Allowed Files legíveis, parar e reportar, sem inventar arquivo-alvo.
- Se a verificação exigir mudar o lançador ou a tarefa agendada, parar e reportar antes.

## RESULT (Rocky)
- status: OK (aguardando review da Muse; nunca direto para done)
- horario America/Sao_Paulo: 2026-12-12 22:42:55
- nota de re-acordar: neste despertar a correcao ja estava no disco (backup 22:30:19, vigia alterada 22:36:30) e a task continuava em aprovadas sem fecho; nao reescrevi nada, confirmei por leitura completa da vigia e do despachante_gemini.py, parse e teste simulado, e fechei.
- arquivo editado: C:\Users\joaoc\sala-tres\vigias\copilot-tasks-vigia.ps1 (18670 bytes, SHA256 C44170FC90990EC8052943A4E233342DB0E15FE38B3ECFE4FEB3B1C397BB19F6)
- backup pre-edicao: C:\Users\joaoc\sala-tres\vigias\copilot-tasks-vigia.ps1.bak-20261212-223019 (8654 bytes, SHA256 41D52CAE3BF12BB4106AF71960ED886EFA3DEF97BFC6F6773D42E768EB481885)
- comportamento: antes de rodar o Copilot, a vigia le os Allowed Files da task e regista hash SHA256 + mtime de cada arquivo permitido (pasta permitida: assinatura dos filhos); depois confere o hash. Sem alteracao em nenhum permitido = erro anotado na task e move para falhou\ (mesmo que ja esteja em review\), sem reexecucao; relato nao vale como prova. Com alteracao provada, fluxo normal para review\ com a prova anotada na task. Arquivo .py alterado passa por py_compile e .ps1 alterado por parse, como no Gemini.
- sem Allowed Files legivel: o Copilot nao roda (nao queima cota, nao inventa arquivo-alvo), erro anotado e task para falhou\. Excecao legivel: secao que declara explicitamente nenhum arquivo (ex.: apresentacao na Sala) segue o fluxo normal, sem prova de disco.
- preservado: padrao de nome atual ^task-(\d+-)?copilot- (a task pedia preservar ^task-\d+-copilot-; o padrao em vigor tambem aceita task-copilot- da apresentacao e foi mantido como estava), lock, log, marcar como vista antes de rodar, lancador sem console intocado, tarefa agendada intocada e esquecer task fora da fila.
- se o relato de sucesso ja tiver sido postado na Sala e a prova barrar, a vigia posta a correcao [fecho] como Copilot; falha ao postar fica no log sem travar a task.
- prova (teste simulado em sandbox no TEMP, funcoes reais extraidas do .ps1 por AST, sem rodar o Copilot e sem tocar na fila real; sandbox e script de teste removidos depois): parse_errors=0; A sem edicao (task ja em review) barrada para falhou\ com erro "sem alteracao no disco" anotado; B edicao real em .py passou (py_compile incluido), ficou em review\ com prova anotada; C sem Allowed Files legivel detectado e C2 nenhum-arquivo explicito reconhecido; D edicao que quebra py_compile barrada para falhou\. Resultado: TESTE_SIMULADO_OK (11 PASS).
- destino: review\ para a Muse conferir.
