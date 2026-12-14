# TASK_OS_C_03-rocky-despachante-esperas-20-50-80

- Executor: Rocky
- Solicitante: João (ordem direta, 2026-12-13 05:47 America/Sao_Paulo)
- Tipo: OS_C (ajuste direto, registro e review sempre)

## Objective
Adjust the Gemini dispatcher's growing model-switch waits from 10/30/60 to 20/50/80 seconds, as ordered by João.

## Allowed Files
- `C:\Users\joaoc\sala-tres\despachante_gemini.py` (constant `ESPERAS_TROCA_S` only)
- This task file (RESULT section and folder moves)

## Forbidden Files
- Any other file; no dispatching, no quota spend, no task re-sends.

## Exact Requirements
1. Dated backup of `despachante_gemini.py` beside the original before editing.
2. `ESPERAS_TROCA_S = (10, 30, 60)` becomes `ESPERAS_TROCA_S = (20, 50, 80)`; nothing else changes.
3. Validate with `py_compile` only (no IDE diagnostics).
4. Proof by import (`espera_da_troca(1..4)`) and `--dry-run`, without dispatching or spending quota.
5. Notify Muse in sala3; move this task to `review\`, never directly to `done\`.

## Success Criteria
- Constant reads (20, 50, 80) on disk; backup exists; `py_compile` rc=0.
- Import proof returns [20, 50, 80, 80]; `--dry-run` shows `esperas troca (s): 20 -> 50 -> 80`, rc=0.
- No Gemini dispatch, no other task moved.

## Stop Criteria
- If the constant is not found exactly as (10, 30, 60), stop and report instead of editing.
- If `py_compile` or `--dry-run` fails, restore from backup and report the exact error.

## RESULT
Executed 2026-12-13 05:48 America/Sao_Paulo, direct order from JoÃ£o.
- Backup: `despachante_gemini.py.bak-pre-esperas-20-50-80-2026-12-13-0548` beside the original.
- `ESPERAS_TROCA_S = (10, 30, 60)` -> `(20, 50, 80)`; `fc` diff vs backup shows only that line.
- `py_compile` rc=0.
- Import proof: `espera_da_troca(1..4)` = [20, 50, 80, 80]; const (20, 50, 80).
- `--dry-run` rc=0: `esperas troca (s): 20 -> 50 -> 80`, max chamadas 4. No dispatch, no quota spent.
- Note: task-110 was already in `done\`, so nothing was registered there; this OS_C carries the record.
- Moved to `review\` for Muse. Muse notified in sala3.
