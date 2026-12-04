from pathlib import Path
import sqlite3
import json

ROOT = Path(r"C:\Users\joaoc\AppData\Roaming\Code\agentSessionData")
OUT = Path(r"J:\TacticsPVP_Art\AI_Knowledge_Raw")

count = 0

for db in ROOT.rglob("session.db"):

    try:
        c = sqlite3.connect(db)

        n = c.execute(
            "SELECT COUNT(*) FROM assistant_response_parts"
        ).fetchone()[0]

        if n == 0:
            continue

        count += 1

        outfile = OUT / f"session_{count:03d}.md"

        with open(outfile, "w", encoding="utf-8") as f:

            for (parts_json,) in c.execute(
                "SELECT parts FROM assistant_response_parts"
            ):
                parts = json.loads(parts_json)

                for p in parts:
                    if p.get("kind") == "markdown":
                        f.write("\n\n# Resposta\n\n")
                        f.write(p.get("content", ""))
                        f.write("\n")

        print(outfile.name)

    except Exception as e:
        print("ERRO:", db, e)

print("\nExportadas:", count)