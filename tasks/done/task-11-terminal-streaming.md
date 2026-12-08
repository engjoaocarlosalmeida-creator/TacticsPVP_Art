=== TASK (FIX, TERMINAL): Stream Blender output live instead of buffering it all ===

Objective: fix terminal responsiveness only. `proc.communicate(timeout=...)` in `node_blender_autofix.py` buffers all Blender output until Blender finishes, so the ComfyUI terminal looks silent for minutes and then dumps everything out of order. Keep the timeout, keep the 600 second default.

Allowed files:
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\node_blender_autofix.py`
- `J:\TacticsPVP_Art\AI\ComfyUI\custom_nodes\TacticsPVP_BlenderPipeline\blender_scripts\autofix_V01.py`

Read plan: read `node_blender_autofix.py` lines 90 to 146, pause `Start-Sleep -Seconds 3`, read `autofix_V01.py` lines 1 to 53. Do not pause after edits or validation.

Exact requirement: in `node_blender_autofix.py`, replace the `proc.communicate(timeout=timeout_sec)` call with a loop that reads `proc.stdout` line by line, prints each line immediately with `flush=True`, appends it to `output_lines`, and still enforces `timeout_sec` by killing the process and raising `RuntimeError` with the partial output if the timeout expires. In `autofix_V01.py`, add `flush=True` to every `print` call, and keep the existing stage prints `[AUTOFIX_V01] Iniciando Stage 2.1/2.2/2.3`. Do not change any other logic.

Anti-stop: run in one continuous run, resume automatically from the last completed step, if 429 wait 30s and resume. Validate only with `py_compile` using `J:\TacticsPVP_Art\AI\venv\Scripts\python.exe` on both files, 0 errors = finish. Do not wait for IDE diagnostics.
=== TASK END ===
