# Task 52 — Stop producing .glb files that are renamed OBJ text

Executor mode: execute ONLY the Exact Requirements below. Do not diagnose,
do not invent, do not touch any other file. One task, one file, one error.

## Facts (already verified on disk — do not re-investigate)
- `Lutador_F_V01.glb` (04_Ready_Godot\Characters) and
  `Lutador_F_arena_V01.glb` (03_WIP\Lutador_F) are NOT GLB: they are the text
  OBJ renamed (5,893,031 bytes, start with `# Blender 5.2.3 LTS`).
- Root cause, in the ONE file you may edit:
  `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_inspect_export_3d.py`
  - `_resolve_glb()` (around line 41) returns any existing path without
    checking extension or content, so an .obj path is accepted as "glb".
  - `api_export_final_3d()` (around line 90) copies that file to the arena
    destination with `shutil.copy2`, and if the Blender glTF import/export
    fails, silently falls back to `shutil.copy2(glb, dest)` and still
    returns `{"ok": True, ...}`. Zero Silent Errors is violated.

## Exact Requirements (only these)
1. In `_resolve_glb()`, accept a candidate path ONLY if it ends with `.glb`
   (case-insensitive) AND its first 4 bytes are exactly `b"glTF"`.
   Otherwise treat it as not found (continue to the next candidate / return
   None as today).
2. In `api_export_final_3d()`, remove the silent fallback: if the Blender
   subprocess returns non-zero OR `dest` does not exist OR `dest` does not
   start with `b"glTF"`, return
   `{"ok": False, "message": "Export falhou: <stderr tail or reason>"}`.
   Never copy the source file to a `.glb` destination as a fallback.
3. The arena copy (`shutil.copy2(glb, arena_dest)`) may stay, because after
   requirement 1 the source is guaranteed to be a real GLB.
4. Do not change routes, response shapes on success, folder constants, or
   any other function. Do not touch UV, painting, material or rig code.

## Validation (only this)
- `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe -m py_compile` on the edited
  file. 0 errors. No IDE/Pylance diagnostics.
- Read only the line ranges you need (max 120 lines per read, pacing rules
  from tasks\README.md apply).

## Report when done
Move this task file to `J:\TacticsPVP_Art\tasks\review\` (never to done)
and report: file changed, line numbers changed, py_compile result.
Acceptance is verified by Rocky/Muse on disk: a fresh export starts with
`glTF` magic, and exporting with an .obj selected fails loudly instead of
producing a renamed copy.

## RESULT (Rocky, executor, 2026-12-10)
- File changed: node_inspect_export_3d.py (backup .bak-pre-task52 ao lado).
- Lines: 41-63 (_is_real_glb + _resolve_glb com require_real_glb),
  109 (export exige GLB real), 129-131 (fallback silencioso removido,
  falha retorna ok:false com o erro do Blender).
- Preview routes unchanged (OBJ preview continua funcionando).
- Validation: py_compile com o venv do pc00, rc=0.
- Note: ComfyUI precisa reiniciar pra carregar o node novo.
