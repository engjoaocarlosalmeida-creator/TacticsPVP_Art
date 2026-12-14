# Task 46 — Stage 1 node: folder/file dropdowns, remove `forceInput` (`node_paint_stages.py`)

## Objective

Make node 1 (stage 1, views) selectable without typing paths and without a Primitive String node: turn `views_2x_dir` into a dropdown of character folders and `concept_sheet_path` into a dropdown of concept sheets, both scanned from disk in the same style as the existing `clean_obj_path` dropdown, and remove the `"forceInput": True` that forces a link on `concept_sheet_path`. Change only `node_paint_stages.py`. Run tasks in alphabetical order from the tasks folder, one at a time.

## Allowed Files

- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py` (edit this file only)

Do not edit any other file. Do not edit the workflow JSON. Do not edit any `paint/stageN_*.py` file. Do not edit the Blender script.

## Exact Requirements

Indentation: match the existing indentation exactly (this file uses tabs in the stage scripts; keep whatever `node_paint_stages.py` already uses in each spot you touch).

Line numbers below are as read on 09/12/2026. Anchor on the exact code text given, not on the numbers. If a snippet is not found at the given line, search for the exact snippet in this file; if the snippet differs, STOP and report.

1. Read `node_paint_stages.py` lines 1–60 (60 lines max, one read). Find the node-1 input definitions and the existing disk-scan helper used by `clean_obj_path` (search for `clean_obj_path` in the same file). If the node-1 inputs are not in lines 1–60, read the next block of at most 60 lines that holds them, then STOP reading.
2. Remove `"forceInput": True` from the `concept_sheet_path` input, anchored on this snippet (line 23 on 09/12/2026):
   	("STRING", {"default": "", "forceInput": True})
   After the edit it reads:
   	("STRING", {"default": "", "forceInput": False})
   If the file already declares `concept_sheet_path` as a dropdown list (step 4), this step is done by that change instead; do not leave both a STRING input and a dropdown.
3. Change `views_2x_dir` from a free-text path into a dropdown list of full folder paths: every immediate subfolder of `J:\TacticsPVP_Art\Characters\03_WIP`, scanned from disk at import time in the same style as the existing `clean_obj_path` scan. Default value: the `Lutador_F` folder path if it is in the list, otherwise the first entry. List full paths (not bare folder names) so the value already saved in workflow 03 keeps working.
4. Change `concept_sheet_path` into a dropdown list of full file paths: every `Concept_Full_*.png` found by scanning `J:\TacticsPVP_Art\Characters\03_WIP` (including its character subfolders), scanned from disk at import time in the same style as the existing `clean_obj_path` scan. The FIRST entry of the list must be `""` (empty string), so the user can pick "no concept sheet" and the stage uses only the 2X views already in the folder. Default value: `""`.
5. Keep the existing fallback working: the line anchored on (line 37 on 09/12/2026)
   	views_input = concept_sheet_path if concept_sheet_path else views_2x_dir
   must stay exactly as it is, or keep equivalent behavior if the variable names around it change. An empty `concept_sheet_path` must still fall back to `views_2x_dir`.
6. Do NOT: change the node class name, any other input, any stage logic, or any other node. Do NOT run Blender, ComfyUI, or the workflow. Do NOT edit the workflow JSON (deleting the Primitive String node from the workflow is done by the user in ComfyUI after this task lands, and ComfyUI must be restarted to load the changed node).
7. Validate `node_paint_stages.py` with `py_compile` only, using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`. `py_compile` proves syntax only.
8. Move this task file to `tasks\review\` when done. Never move it to `done`. Write the result (what changed, exact lines, `py_compile` output) in a RESULT section at the end of this task file.

## Success Criteria

- `py_compile` passes on `node_paint_stages.py`.
- `concept_sheet_path` no longer has `"forceInput": True`; it is a dropdown whose first entry is `""`.
- `views_2x_dir` is a dropdown of full folder paths under `Characters\03_WIP`, defaulting to the `Lutador_F` folder.
- The `views_input` fallback (empty concept sheet → `views_2x_dir`) is preserved.
- No other line changed.

## Stop Criteria

- If any anchor snippet is not found or differs, stop and report; do not guess.
- If the `clean_obj_path` scan pattern cannot be found in this file, stop and report; do not invent a new scan style.
- If `py_compile` fails, stop and do NOT move the task.
- On a 429, wait the retry delay or 30 seconds and resume from the last completed step, after checking the disk.

## RESULT



## RESULT (despachante_gemini.py)
- status: OK
- modelo: gemini-3.1-flash-lite
- horario America/Sao_Paulo: 2026-12-12 20:58:47
- mensagem na Sala: id 833 (postada como Gemini)

## REVISAO (Muse, 2026-12-12) - DEVOLVIDA
- Erro unico: node_paint_stages.py nao foi alterado - concept_sheet_path continua STRING com forceInput True e views_2x_dir continua STRING de texto livre; nenhum dropdown foi criado (py_compile passa, mas os requisitos 2-4 nao foram aplicados).


## RESULT (despachante_gemini.py)
- status: ERRO
- modelo: gemini-3.1-flash-lite (Gemini CLI, auto_edit)
- horario America/Sao_Paulo: 2026-12-12 21:29:27
- erro: Gemini CLI exit=1: Warning: 256-color support not detected. Using a terminal with at least 256-color support is recommended for a better visual experience.
Ripgrep is not available. Falling back to GrepTool.
Failed to parse Windows process table snapshot JSON: SyntaxError: Bad control character in string literal in JSON at position 128594 (line 1 column 128595)
    at JSON.parse (<anonymous>)
    at getProcessTableWindows (file:///C:/Users/joaoc/AppData/Roaming/npm/node_modules/@google/gemini-cli/bundle/chunk-57FP
- aviso na Sala: id 854


## RESULT (despachante_gemini.py)
- status: ERRO
- modelo: gemini-3.1-flash-lite (Gemini CLI, auto_edit)
- horario America/Sao_Paulo: 2026-12-12 21:59:11
- erro: Gemini CLI exit=1: Warning: 256-color support not detected. Using a terminal with at least 256-color support is recommended for a better visual experience.
Ripgrep is not available. Falling back to GrepTool.
Failed to parse Windows process table snapshot JSON: SyntaxError: Bad control character in string literal in JSON at position 130838 (line 1 column 130839)
    at JSON.parse (<anonymous>)
    at getProcessTableWindows (file:///C:/Users/joaoc/AppData/Roaming/npm/node_modules/@google/gemini-cli/bundle/chunk-57FP
- aviso na Sala: id 865

## RESULT
- status: OK
- alteracoes:
  - Em `node_paint_stages.py`, importado `glob` e adicionados scans locais no padrao do helper `_scan_clean_objs`.
  - `concept_sheet_path` passou de STRING com `forceInput` para dropdown iniciado por `""`, escaneando `Concept_Full_*.png` em `Characters\03_WIP` e subpastas.
  - `views_2x_dir` passou de texto livre para dropdown com subpastas imediatas completas de `Characters\03_WIP`; o padrao e `Lutador_F` quando presente.
  - Preservada a linha `views_input = concept_sheet_path if concept_sheet_path else views_2x_dir`.
- validacao: `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_paint_stages.py`
- py_compile output: sem stdout/stderr; exit code 0
- mensagem na Sala 3: id 868
