import json
import re
from pathlib import Path
from html import unescape

JSON_FILE = Path(
    r"J:\TacticsPVP_Art\AI_knowledge\AI_Knowledge_Live\04.12.2026\takeout-20261204T134425Z-1-001\Takeout\Minha atividade\Gemini Apps\Minhaatividade.json"
)

OUT_DIR = Path(
    r"J:\TacticsPVP_Art\AI_knowledge\AI_Knowledge_Raw"
)

OUT_DIR.mkdir(parents=True, exist_ok=True)

with open(JSON_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

count = 0

for item in data:

    title = item.get("title", "Sem título").strip()
    time = item.get("time", "")

    parts = []

    for html_item in item.get("safeHtmlItem", []):
        txt = html_item.get("html", "")

        txt = unescape(txt)

        txt = re.sub(r"<br\s*/?>", "\n", txt, flags=re.IGNORECASE)
        txt = re.sub(r"</p>", "\n\n", txt, flags=re.IGNORECASE)
        txt = re.sub(r"<[^>]+>", "", txt)

        txt = txt.strip()

        if txt:
            parts.append(txt)

    content = "\n\n".join(parts).strip()

    if not content:
        continue

    count += 1

    safe_title = re.sub(r'[<>:"/\\|?*]', "_", title)
    safe_title = safe_title[:80]

    md = f"""# {title}

Data: {time}

---

{content}
"""

    outfile = OUT_DIR / f"gemini_{count:04d}.md"

    outfile.write_text(md, encoding="utf-8")

print(f"Arquivos gerados: {count}")
