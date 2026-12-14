# Task queue — READ THIS FIRST, THEN EXECUTE

You are the executor, not the architect. Do NOT diagnose, do NOT decide, do NOT invent. Execute ONLY what the task file says, one task at a time, in alphabetical order.

## Start here
1. List the files in `J:\TacticsPVP_Art\tasks\` (this folder).
2. Take the FIRST task file alphabetically that is still in this folder. Do NOT take a file from `review\` or `done\`.
3. Read that task file completely, then execute ONLY its Exact Requirements.
4. Validate ONLY with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`. For a JSON task, validate ONLY with `python -m json.tool`. `py_compile` proves syntax only.
5. If validation passes (0 errors), move that task file to `J:\TacticsPVP_Art\tasks\review\`. Do NOT move it to `done`. Muse reviews it and moves it to `done` herself.
6. Take the NEXT task file alphabetically in this folder and repeat from step 3.
7. When no task file is left in this folder, STOP and report a short summary: which tasks were done, in order.

## Rules for every task
- One task, one file, one error. Do NOT join two tasks. Do NOT skip a task.
- Read only the line ranges the task gives. Maximum 120 lines per read.
- Pace large reads only between reads: `Start-Sleep -Seconds 3` after a read of 1-60 lines, `Start-Sleep -Seconds 8` after a read of 61-120 lines, ONLY if another large read follows. Never pace before or after the final edit or validation.
- Do NOT wait for IDE / Pylance diagnostics. Validation is `py_compile` only.
- If validation fails, do NOT move the task. Stop and report the error.
- If a 429 quota error occurs, wait 30 seconds and resume the SAME task from the last completed step. Do NOT restart the task.
- If you stop for any reason, resume from the last completed step when the user says "continue". Do NOT restart.
- Do NOT create new tasks. Do NOT execute anything outside this folder.

## Folders
- This folder: the queue. Only files here are to be executed.
- `review\`: tasks waiting for Muse's review. Do NOT execute, do NOT move to `done`.
- `done\`: tasks already reviewed and approved. Do NOT re-run.

## Fonte da verdade (2026-12-14, TASK_OS_C_17)
As pastas de estado (rascunho/aprovadas/review/done/falhou/canceladas/Reprovadas) sao a verdade unica das tasks. O SQLite tasks_db foi arquivado em J:\TacticsPVP_Art\tasks_db-arquivado-20261214.zip e removido do caminho ativo; nao recriar ledger sem decisao do Joao.
