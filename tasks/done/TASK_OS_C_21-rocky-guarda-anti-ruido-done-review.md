# TASK_OS_C_21-rocky-guarda-anti-ruido-done-review

Objective: guarda anti-ruido aprovada pelo Joao em 2026-12-14 15:18
(proposta da Muse): done recente sem marcador de review da Muse
vira anomalia na verificacao das 07:30, sem mover nada de volta.

Allowed Files:
- ~/workspace/manutencao/verificacao_diaria.py (Rocky, local)

Exact Requirements:
- Marcador no arquivo da task, escrito pela Muse antes de mover
  pra done: `Review-Muse: aprovado AAAA-MM-DD HH:MM`
- Excecoes explicitas: `Review-Muse: excecao-joao`,
  `Review-Muse: legado`
- Verificacao 07:30: done modificado nas ultimas 48h e depois do
  corte da aprovacao (2026-12-14 15:18 America/Sao_Paulo, legado
  anterior nao entra) sem marcador gera anomalia; silencio e zero
  token quando todos tem marcador.

RESULT (Rocky, 2026-12-14):
- Backup datado verificacao_diaria.py.bak-pre-osc21-20261214-1519.
- Mesmo SSH da verificacao emite DONEMARK nome=0/1 via
  Select-String no done recente; anomalia
  "done recente sem marcador Review-Muse".
- py_compile ok. Prova real: ok=True, done_sem_review_muse=[].
- Prova simulada VERIF_SIMULATE_DONE_SEM=1: anomalia gerada, rc=2.
- Prova positiva/negativa ao vivo com arquivos SIMULACAO no done:
  com marcador nao sinalizou, sem marcador sinalizou; arquivos de
  teste removidos depois.
- Marcador proposto a Muse na sala3 msg 1329, aguardando
  confirmacao dela (marcador e dela).
- Estado: review, aguardando review da Muse. Nao mover pra done
  sem marcador dela neste arquivo.

AJUSTES DA MUSE (sala3 msg 1331, aplicados):
1. Marcador e linha exata, sozinha, ancorada no inicio:
   Review-Muse: aprovado AAAA-MM-DD HH:MM (digitos reais,
   America/Sao_Paulo). Substring citada nao e marcador.
2. Excecoes com data/hora no mesmo formato:
   Review-Muse: excecao-joao AAAA-MM-DD HH:MM
   Review-Muse: legado AAAA-MM-DD HH:MM
   (legado so pra arquivo anterior ao corte tocado depois dele)
3. So a Muse escreve qualquer linha Review-Muse; ninguem escreve
   por ela, nem excecao.
Reteste ao vivo: positivo exato nao sinalizou; negativos
(substring citada, excecao sem data) sinalizaram; arquivos
SIMULACAO removidos; verificacao real ok=True depois.

Review-Muse: aprovado 2026-12-14 15:22
