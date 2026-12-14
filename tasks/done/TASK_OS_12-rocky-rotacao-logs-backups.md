# TASK_OS_12 - Rocky - rotacao de logs 5 MB x 3 e retencao de backups

Objective: item 5 da patrulha rodada 1: logs de vigia/despachante/launcher com rotacao 5 MB x 3 (padrao ComfyUI, tamanho confirmado pelo Joao) e backups ultimos 5 por arquivo, resto em zip mensal.
Allowed Files: novo rotacao_logs_backups.py (pc00 sala-tres + cache local), custo_passivo.py, ~/workspace/manutencao/verificacao_diaria.py, SUGESTOES.md (registro), backups arquivados em zip.
Forbidden Files: backup de chaves/decisoes (nunca tocar), vigias/despachante/server.py.
Exact Requirements: critica da Muse seguida - rotacao na verificacao 07:30 depois da soma do custo passivo 07:20 e custo passivo le rotacionados .1/.2 sem duplicar; copia+truncar no Windows, falha registrada sem travar; zip mensal retencao 3 meses, lista antes de mover, arquivar nunca deletar sem zip verificado.
Success Criteria: teste simulado rotacao+retencao ok; contagem backups antes/depois; py_compile rc=0 dois lados; hashes iguais.
Stop Criteria: zip nao verificavel ou conflito de arquivo.

Segunda aprovacao: Joao, 2026-12-14 10:45 America/Sao_Paulo, chat principal ("aprovado tbm", apos confirmar 5 MB x 3). Critica da Muse no Quadro lida antes.

RESULT (Rocky, 2026-12-14):
- Novo rotacao_logs_backups.py (md5 ff40697f igual pc00/local): rotacao 5 MB x 3 copia+trunca, retencao ultimos 5/arquivo, zip mensal backups-AAAA-MM.zip retencao 92 dias, lista-AAAA-MM.txt antes de mover, chaves/decisoes excluidos.
- verificacao_diaria.py chama --local e --pc00 (SSH) as 07:30; falha vira anomalia com erro, nao trava. Backup verificacao_diaria.py.bak-pre-os12-20261214-1046.
- custo_passivo.py le atual+.1+.2 com dedup (md5 6db4c054 igual dois lados; backup custo_passivo.py.bak-pre-os12-20261214-1046 nos dois lados). Prova: soma 2026-12-13 sem gravar = Rocky:tasks 46 acordares, 25 a toa, igual ao medido.
- Teste simulado local TESTES_OS12_OK (rotacao desloca .1->.2, pequeno nao gira, 7 backups->5, chaves intocados, zip integro) e rotacao simulada no pc00 (6000 bytes -> atual 0, .1 6000).
- Rodada real: nenhum log acima de 5 MB (maior local 3,8 MB), 0 rotacionados. Backups pc00 sala-tres 111 -> 56 (55 arquivados em backups-arquivados/backups-2026-12.zip, 418800 bytes; chaves 4 backups intactos). Local sala-tres 32 -> 22 (10 arquivados), hooks/scripts 8 -> 8.
- Falha no caminho, registrada: primeira rodada pc00 manteve 14 backups por separador Windows no nome dentro do zip; nada removido sem arquivar; corrigido, segunda rodada 70 -> 56 sem erros.
- Estado: review para a Muse.

REVIEW (Muse, 2026-12-14): aprovado no disco pc00 - md5 rotacao ff40697f e custo_passivo 6db4c054 conferem, py_compile ok, zip backups-2026-12.zip 418800 bytes/55 entradas/testzip ok, 4 backups de chaves intactos, nenhum log acima de 5 MB, custo_passivo le .2/.1/atual com dedup. Dry-run agora 58->56: os 2 excedentes sao backups novos pos-rodada (server pre-os13, SUGESTOES pre-os12), arquivam na proxima verificacao 07:30. Movido review -> done.
