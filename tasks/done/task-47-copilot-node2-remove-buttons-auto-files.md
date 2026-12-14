# Task 47 — Node 2: remove the 3 buttons, create all files automatically when the node finishes (`web/inspect_export_btn.js`)

## Objective

Node 2 ("2. Visualizador 3D & Exportar Godot (.glb)", `TacticsInspectAndExport3D`) currently needs 3 manual button clicks to produce its files. Make it fully automatic: delete all 3 buttons from the node, and when the node finishes executing, run the same two server calls the buttons made — preview first, then final export — so every file is created with no click. The inspect-animation call is dropped entirely: Blender must no longer open on its own. Change only `web/inspect_export_btn.js`. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\web\inspect_export_btn.js` (edit this file only)

Do not edit any other file. Do not edit `node_inspect_export_3d.py` (read-only verification in step 1 only). Do not edit the workflow JSON — the buttons are added by this JS at node creation, so removing them here removes them from the node on next load. Do not edit any other JS file (`tactics_export_button.js` belongs to a different node and stays untouched).

## Exact Requirements

Indentation: match the existing indentation exactly (this file uses 4 spaces). Read at most 120 lines per read.

Line numbers below are as read on 09/12/2026. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given line, search for the exact snippet in this file; if the snippet differs, STOP and report.

1. Read `inspect_export_btn.js` lines 1–82 (the whole file, 82 lines, one read). Then verify, read-only, that the server routes exist: search `node_inspect_export_3d.py` for the exact strings `stage_preview_3d` and `export_final_3d`. Both must be found. If either is missing, STOP and report; do not invent a new call. (Do not open or run Blender, ComfyUI, or the workflow for this check.)
2. Delete the "CARREGAR NO VISOR 3D" button block, anchored on this snippet (line 14 on 09/12/2026):
   `this.addWidget("button", "CARREGAR NO VISOR 3D", null, async () => {`
   Delete from that line through its closing `});` (line 28 on 09/12/2026), i.e. the whole block including the `fetch("/tactics/stage_preview_3d", ...)` call and the `SaveGLB` viewer push. Do not leave a dangling comma or empty block behind.
3. Delete the "INSPECIONAR ANIMAÇÃO (BLENDER)" button block, anchored on this snippet (line 30 on 09/12/2026):
   `this.addWidget("button", "INSPECIONAR ANIMAÇÃO (BLENDER)", null, async () => {`
   Delete from that line through its closing `});` (line 40 on 09/12/2026), i.e. the whole block including the `fetch("/tactics/inspect_anim_3d", ...)`. After this step nothing in the file may call `inspect_anim_3d`.
4. Delete the "EXPORTAR GLB FINAL" button block, anchored on this snippet (line 42 on 09/12/2026):
   `this.addWidget("button", "EXPORTAR GLB FINAL", null, async () => {`
   Delete from that line through its closing `});` (line 52 on 09/12/2026), i.e. the whole block including the `fetch("/tactics/export_final_3d", ...)` call and its `alert(...)`. Do not leave a dangling comma or empty block behind.
5. Keep the existing `onExecuted` parsing exactly as it is: the block starting at line 55 (`const origExec = this.onExecuted;`) through the `GLB:` regex match, `this._lastGlb = full`, and the updates to the `arquivo_existente` dropdown and the `nome_arquivo` widget must stay untouched. This parsing must still run first when the node finishes, because the automatic calls in step 6 need `this._lastGlb` and `nome_arquivo` already updated.
6. Inside the same `onExecuted`, AFTER the existing parsing block finishes (after the closing of the `if (m && m[1]) { ... }` block), add the two automatic calls, in this order, reusing the exact payloads and handling the buttons used:
   a. Preview: same as the deleted button 1 — `fetch("/tactics/stage_preview_3d", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ selected_glb, glb_path: this._lastGlb }) })`, where `selected_glb` is read from the `arquivo_existente` widget exactly as the button did. On `!j.ok`, `alert("Erro: " + j.message)` and STOP (do not run the export). On success, push the result into the `SaveGLB` node exactly as the button did (`saveNode.onExecuted({ "3d": [{ filename: j.filename, subfolder: j.subfolder, type: j.type }] })` + `app.graph.setDirtyCanvas(true, true)`).
   b. Final export: same as the deleted button 3 — `fetch("/tactics/export_final_3d", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ name, selected_glb, glb_path: this._lastGlb }) })`, where `name` is read from the `nome_arquivo` widget exactly as the button did. Keep the button's alert: `alert(j.ok ? `Exportado com sucesso:\n${j.message}` : `Erro: ${j.message}`)`.
   c. Both calls must be awaited in sequence (preview first, export second) inside the `onExecuted` handler. If `onExecuted` is not async, make only the added part await safely (e.g. an async IIFE) without changing the signature or behavior of the existing parsing code.
7. Keep the `this.setSize(this.computeSize());` line (line 54 on 09/12/2026) so the node shrinks after the buttons are gone. Keep `this._lastGlb = "";` (line 10) and the `nome_arquivo` default fix-up. Do NOT: change the node name `TacticsInspectAndExport3D`, the extension name, any widget name, any other node, or any server route. Do NOT run Blender, ComfyUI, or the workflow. Do NOT edit the workflow JSON.
8. Validate `inspect_export_btn.js` with `node --check` only (Node v22.15.0 is on the PC). `node --check` proves syntax only. Do NOT restart ComfyUI yourself — the user restarts it and refreshes the browser to load the changed JS.
9. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what changed, exact lines, `node --check` output) in a RESULT section at the end of this task file.

## Success Criteria

- `node --check` passes on `inspect_export_btn.js`.
- No `addWidget("button", ...)` call remains in the file; the strings `CARREGAR NO VISOR 3D`, `INSPECIONAR ANIMAÇÃO (BLENDER)` and `EXPORTAR GLB FINAL` are gone from it.
- Nothing in the file calls `inspect_anim_3d` anymore.
- When the node finishes, `onExecuted` still parses the `GLB:` output first, then calls `stage_preview_3d` and then `export_final_3d` with the same payloads the buttons used.
- The `SaveGLB` viewer push and the export alert behave as the buttons did.
- No other line changed.

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If `stage_preview_3d` or `export_final_3d` is not found in `node_inspect_export_3d.py`, stop and report; do not invent a call.
- If `node --check` fails, stop and do NOT move the task.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT

- Removidos os três blocos `addWidget("button", ...)` de `inspect_export_btn.js`; removidas as ações de carregar visor, inspeção no Blender e exportação manual.
- Mantido o parsing `GLB:` de `onExecuted` e adicionada a execução automática sequencial de `/tactics/stage_preview_3d` e `/tactics/export_final_3d` após o parsing.
- Mantidos o push do resultado ao nó `SaveGLB`, o `setDirtyCanvas`, o alert de exportação e o `setSize(this.computeSize())`.
- Validação: `node --check "J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\web\inspect_export_btn.js"` passou com exit code 0 e nenhuma saída.
- Sala3: mensagem id 864.
