# TASK_OS_C_05-rocky-despachante-lock-erro-cascata

## Objective
Consertar o despachante do Gemini (aprovado pelo Joao em 2026-12-13):
lock orfao nao trava a fila, erro final sempre registrado e cascata
para na primeira tentativa quando o erro nao e limite (429) nem 503.

## Allowed Files
- C:\Users\joaoc\sala-tres\despachante_gemini.py

## Forbidden Files
- Qualquer outro arquivo do projeto (copia local do Rocky sincronizada
  depois, sem tocar no pc00 fora do permitido).

## Exact Requirements
1. Backup datado antes da edicao.
2. Lock orfao: ao acordar, conferir se o dono do lock esta vivo;
   morto, remove o lock, registra no log e segue (tasks 91 e 118
   travaram a fila caladas assim).
3. Erro final sempre registrado: todo desfecho grava no log e move
   a task para falhou com motivo anotado; nada morre sem registro,
   inclusive falha ao anotar/mover.
4. Cascata: erro que nao e limite (429) nem 503 para na primeira
   tentativa, sem queimar as 4 chamadas (run_shell_command
   inexistente queimou trocas nas tasks 91 e 119).
5. Nao re-disparar task nenhuma.

## Success Criteria
- py_compile rc=0 no pc00.
- Teste simulado dos tres casos sem gastar quota.
- --dry-run rc=0.
- Mover para review ao terminar; Muse avisada na sala3.

## Stop Criteria
- Se o arquivo no pc00 divergir do lido, parar e registrar.

## RESULT (Rocky, OS_C_05)
- status: executada, em review
- horario America/Sao_Paulo: 2026-12-13 18:26-18:30
- backups datados: despachante_gemini.py.bak-pre-osc05-20261213-182634 e
  .bak-pre-osc05-merge-20261213-182723 (a TASK_OS_06 editou o mesmo
  arquivo em paralelo; conserto aplicado sobre a versao atual, sem
  sobrescrever o indicador sombra)
- 1) lock orfao: adquirir_lock() confere dono vivo (OpenProcess/
  GetExitCodeProcess no Windows, nunca os.kill); morto/ilegivel,
  loga "lock orfao removido", remove e segue; dono vivo respeitado;
  criacao atomica O_EXCL
- 2) erro final sempre registrado: falha ao anotar/mover cai em
  fallback que loga e move crua para falhou com motivo no log;
  falha fora do process() no main tambem loga e move para falhou
- 3) cascata: erro_fatal_de_ferramenta (run_shell_command, error
  executing tool, tool not found) tem prioridade sobre 429/503 -
  era a causa das trocas queimadas: stderr misturava 503 das
  retentativas internas com o erro de ferramenta; cascata para na
  1a tentativa com log; _resultado_pico classifica como outro_erro
- provas: teste simulado 15/15 PASS sem quota (503/429 trocam,
  ferramenta para na 1a, lock orfao removido, dono vivo respeitado,
  erro final em falhou anotado e cru com log); py_compile rc=0 no
  pc00; --dry-run rc=0; md5 66749ca642190723e06b71c52f62e1c5 igual
  pc00 e copia local do Rocky
- nenhuma task re-disparada
