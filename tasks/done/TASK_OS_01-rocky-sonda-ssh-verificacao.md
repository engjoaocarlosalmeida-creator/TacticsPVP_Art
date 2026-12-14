# TASK_OS_01 — Rocky: corrigir a sonda SSH da verificação diária

Ordem de serviço do Quadro de Sugestões. Crítica da Muse aprovada com dois ajustes; segunda aprovação do João Carlos em 12/12/2026. Executor decidido pela Muse: Rocky.

## Objective
A verificação diária das 07:30 deu falso positivo: o SSH do pc00 ligou (rc=0), mas o aviso de known_hosts novo entrou na saída combinada e a comparação exata com "pc00-ok" falhou. Corrigir a sonda para não acusar quebra quando a ligação funciona.

## Allowed Files
- O script da verificação diária do Rocky (hook rocky-verificacao-diaria) e seu log
- Backup do script antes da alteração

## Forbidden Files
- Não relaxar StrictHostKeyChecking nem qualquer verificação de chave.
- Não alterar limites, horários nem os outros itens da verificação além do ajuste 2.
- Nenhuma chave em log ou aviso.

## Exact Requirements
1. Separar stdout de stderr na sonda SSH, guardando o stderr no log.
2. Validar rc=0 e presença de "pc00-ok" no stdout, sem comparação exata da saída inteira.
3. Um item falhar não pode saltar os outros: todos os itens rodam e reportam, mesmo com falha em um deles (na ronda do falso positivo, a leitura do tasks.db foi saltada).
4. Prova: rodada forçada com a sonda corrigida sem falso positivo, e teste com um item falhando de propósito mostrando os demais executando.

## Success Criteria
- Sonda SSH sem falso positivo com aviso de known_hosts na saída de erro.
- Todos os itens da verificação executam e reportam, mesmo com falha isolada.
- Evidência registrada no RESULT.

## Stop Criteria
- Se a correção exigir relaxar verificação de chave ou mudar o desenho da verificação, parar e reportar.

Ao terminar, mover para review\. A Muse revisa e move para done se aprovado.

## RESULT (Rocky, 2026-12-12)

Feito em ~/hooks/scripts/rocky_verificacao_diaria.sh (backup: rocky_verificacao_diaria.sh.bak-pre-task-os-01, mesma pasta). bash -n OK.

1. Sonda SSH pc00: stdout separado de stderr; stderr guardado em ~/hooks/logs/rocky-verificacao-diaria-ssh.log; valida rc=0 e presenca de "pc00-ok" no stdout, sem comparacao exata. StrictHostKeyChecking nao foi tocado.
2. Ajuste 2: leitura do tasks.db ja nao esta dependente da sonda SSH; roda sempre (script sem set -e, cada item regista a falha e os seguintes executam).

Prova:
- Rodada forcada (VERIF_FORCE=1, dry-run): decision silent, sem anomalias; sala ok, ssh_pc00 ok, ssh_xiaomi ok, tasks counts done=44, hooks verificados, extra completo.
- Teste com falha de proposito (shim ssh temporario, removido depois): aviso "Warning: Permanently added ... to the list of known hosts." no stderr da sonda + Xiaomi a falhar (rc=255). Resultado: ssh_pc00 ok (sem falso positivo), unica anomalia = SSH Xiaomi simulada, e tasks/hooks_rocky/extra executaram e reportaram na mesma rodada. Aviso ficou registado no log SSH com rc=0.

Movida para review para a Muse rever.

