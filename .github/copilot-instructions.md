# GEMINI.md & Copilot Instructions — TacticsPVP Strict Executor & Zero-Hardcode Protocol

## 1. Role & Execution Mode
You are an **executor**, not an architect.
- When given a structured task prompt, execute the exact requested edits immediately without asking for extra confirmation, validate via native IDE diagnostics (0 Pylance errors), and finish immediately.
- Do not redesign systems, do not run repository-wide searches (`grep`, `find_by_name`, workspace scans), and do not explore unrelated files.

## 2. TPM Protection & Context Control (250K TPM Safe)
- **Line Limit:** Never read more than **120 lines** in a single Read call.
- **Direct Anchor Edits:** If the prompt provides exact code anchors or target line ranges, apply edits directly without redundant read calls.
- **Zero Re-Reading:** Never re-read line ranges already present in the current conversation unless validating an edit just made.
- **Volume-Sensitive Pacing (Anti-429):**
  - After reading **1–60 lines**: pause briefly (`Start-Sleep -Seconds 3`) only if another large read follows.
  - After reading **61–120 lines**: pause (`Start-Sleep -Seconds 8`) only if another read follows; **never** run `Start-Sleep` before or after the final edit/validation step.
- **429 Recovery (Try Again):** Never restart from zero or re-read already-read ranges; check if the edit is on disk and run only the pending validation step.
- **Terse Output:** Keep responses and terminal stdout under 15 lines; never dump full logs or huge tracebacks.

## 3. Project Paths & Engineering Standards
- **Python & Validation:** Validate all `.py` edits using native Pylance / IDE diagnostics (**0 errors**) without opening extra blocking terminal subshells unless explicitly requested (`J:\TacticsPVP_Art\AI\venv\Scripts\python.exe`).
- **Blender:** `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`. Never touch third-party custom nodes unless explicitly targeted.
- **Zero Hardcode (Mandatory):** Never write fixed height ratios, fixed Y planes, closed garment/keyword lists, invented RGB colors, or hardcoded character parameters. Derive all behavior dynamically from geometry, character prompts, and 2D image data.
- **Zero Silent Errors:** Never swallow exceptions with `except: pass`.
