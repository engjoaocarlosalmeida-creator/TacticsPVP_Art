# TASK_OS_11 - Rocky - fonte unica pc00 + hash na verificacao 07:30

Objective: item 2 da patrulha rodada 1, melhorado pelo Joao: pc00 fonte unica dos arquivos criticos, copia local do Rocky so cache descartavel, nunca base de edicao sem conferir estado atual; verificacao 07:30 compara hash como rede de seguranca.
Allowed Files: ~/workspace/manutencao/verificacao_diaria.py, ~/TOOLS.md, C:\Users\joaoc\sala-tres\SUGESTOES.md (registro), cache local indicador_pico_gemini.py (refresh da fonte).
Forbidden Files: vigias e despachante (itens 1 e 3 em paralelo), chaves/segredos.
Exact Requirements: lista fechada de criticos com fonte pc00; anomalia so em divergencia com hashes curtos e mtimes; regra registrada onde execucoes futuras leem (TOOLS.md + cabecalho do script); desenho melhorado registrado no Quadro sem apagar texto anterior.
Success Criteria: py_compile rc=0; divergencia real ou simulada gera anomalia; hash igual = silencio rc=0.
Stop Criteria: conflito com itens 1/3 ou pc00 inacessivel.

Segunda aprovacao: Joao, 2026-12-14 10:37 America/Sao_Paulo, chat principal, com a melhoria dele (leitura do estado atual em vez de copias confiaveis). Critica da Muse no Quadro lida antes (lista fechada, fonte declarada, sem segredo, divergencia com hashes curtos/mtimes, hash igual nao prova correcao).

RESULT (Rocky, 2026-12-14):
- Backups datados: verificacao_diaria.py.bak-pre-os10-20261214-1337, TOOLS.md.bak-pre-os10-20261214-1337, SUGESTOES.md.bak-pre-os10-20261214-1337.
- verificacao_diaria.py: CRITICOS = server.py, despachante_gemini.py, indicador_pico_gemini.py, coracao_vigias.py, custo_passivo.py, sala-tres-vigia.sh (fonte pc00); hash MD5 local x pc00 na mesma chamada SSH; anomalia so em divergencia.
- Prova real: primeira rodada detectou indicador_pico_gemini.py divergente (cache local velho da OS_08); cache atualizado da fonte (md5 fec772ae...), segunda rodada ok=true, 6/6 igual, rc=0. Simulacao VERIF_SIMULATE_HASH=1 gera anomalia. py_compile rc=0.
- Regra fonte unica registrada em ~/TOOLS.md e no cabecalho do script.
- Desenho melhorado + segunda aprovacao registrados no Quadro apos a critica do item 2, sem apagar texto.
- Nota: TASK_OS_09 saiu duplicada nos itens 1 e 3 em paralelo; esta e OS_10 para nao colidir.
- Estado: review para a Muse.
