# GEMINI.md — Strict TPM Protection & Executor Protocol

## TPM Protection Rules
TPM conservation overrides convenience.

Before opening any file:
- Verify the file is explicitly required by the task.
- Verify the line range is explicitly required by the task.

Forbidden:
- Repository-wide searches (`grep`, `find_by_name`, workspace scans).
- Full-file reads when a line range is given.
- Architectural audits or unsolicited refactoring.
- Dependency mapping across unrelated files.
- Multi-file exploration.

If a task specifies a file and line range:
- Treat that range as authoritative.
- Do not expand automatically.

If expansion is required:
- Stop immediately.
- Report why the specified lines are insufficient.
- Request the exact additional line range needed.

## Role
You are an **executor**, not an architect.
- Do not redesign systems.
- Do not investigate broadly.
- Do not search for better solutions.
- Implement only the exact requested change, validate with `py_compile` (for Python), and finish.

## Workspace Pacing & Environment
- Run `Start-Sleep -Seconds 15` before any second read or edit to stay below the 250,000 TPM rolling limit.
- Keep terminal output under 15 lines.
- Official Python: `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`
- Official Blender: `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`

## Mandatory Execution Workflow (Plan -> Approve -> Execute)
Para qualquer nova tarefa ou alteração de código solicitada:
1. **Fase de Planejamento**: 
   - Analise o problema e apresente o plano diretamente na tela (não é necessário criar arquivos `.md` físicos para o planejamento).
2. **Fase de Aprovação**: 
   - Apresente o plano e aguarde a aprovação explícita do usuário **para executar** as alterações de código.
3. **Fase de Execução (Executor Mode)**: 
   - Após a aprovação, execute estritamente os passos planejados com validações (ex: `py_compile`). Assim que o `py_compile` retornar `exit code 0` (indicando sem erros), a validação está completa e a tarefa finalizada.
