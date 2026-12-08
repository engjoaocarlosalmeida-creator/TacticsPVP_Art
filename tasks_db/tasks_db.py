#!/usr/bin/env python3
"""Tasks ledger for TacticsPVP_Art - SQLite trace, files stay the truth for content.

Usage (run on pc00, from J:\\TacticsPVP_Art\\tasks_db\\):
  python tasks_db.py init
  python tasks_db.py sync        # scan tasks/, review/, done/ and upsert status
  python tasks_db.py list
  python tasks_db.py claim --agent Hydrogen
  python tasks_db.py set-status <file.md> review --agent Hydrogen
  python tasks_db.py set-status <file.md> done --agent Muse --detail "review passed"
  python tasks_db.py history <file.md>

Rules:
- .md files are the task content. The DB only stores status / traces.
- Claim is atomic: BEGIN IMMEDIATE, take oldest queued file alphabetically.
- Never edit the DB by hand with raw SQL from an agent; use this script.
- DB file lives here, next to this script, NOT in OneDrive / Google Drive.
"""
import argparse
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB_PATH = BASE / "tasks.db"
TASKS_DIR = Path(r"J:\TacticsPVP_Art\tasks")

STATUSES = ("queued", "running", "review", "done", "failed")

SCHEMA = """
PRAGMA journal_mode=WAL;
PRAGMA busy_timeout=5000;
CREATE TABLE IF NOT EXISTS tasks (
  file_name TEXT PRIMARY KEY,
  status TEXT NOT NULL CHECK (status IN ('queued','running','review','done','failed')),
  agent TEXT,
  created_at TEXT,
  claimed_at TEXT,
  started_at TEXT,
  finished_at TEXT,
  attempts INTEGER NOT NULL DEFAULT 0,
  last_error TEXT,
  review_result TEXT
);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  file_name TEXT NOT NULL,
  event TEXT NOT NULL,
  agent TEXT,
  detail TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status, file_name);
CREATE INDEX IF NOT EXISTS idx_events_file ON events(file_name, id);
"""


def connect():
    con = sqlite3.connect(str(DB_PATH))
    con.execute("PRAGMA busy_timeout=5000")
    con.execute("PRAGMA journal_mode=WAL")
    return con


def log_event(con, file_name, event, agent=None, detail=None):
    con.execute(
        "INSERT INTO events (file_name, event, agent, detail) VALUES (?, ?, ?, ?)",
        (file_name, event, agent, detail),
    )


def cmd_init(_args):
    con = connect()
    try:
        con.executescript(SCHEMA)
        con.commit()
        print(f"OK init {DB_PATH}")
    finally:
        con.close()


def scan_disk():
    """Return {file_name: status} from folder location."""
    found = {}
    if not TASKS_DIR.exists():
        print(f"tasks dir not found: {TASKS_DIR}", file=sys.stderr)
        return found
    for name, status in (("", "queued"), ("review", "review"), ("done", "done")):
        d = TASKS_DIR / name if name else TASKS_DIR
        if not d.exists():
            continue
        for p in sorted(d.glob("task-*.md")):
            found[p.name] = status
    return found


def cmd_sync(_args):
    con = connect()
    try:
        con.executescript(SCHEMA)
        found = scan_disk()
        cur = con.cursor()
        for file_name, status in sorted(found.items()):
            row = cur.execute(
                "SELECT status FROM tasks WHERE file_name=?", (file_name,)
            ).fetchone()
            if row is None:
                cur.execute(
                    "INSERT INTO tasks (file_name, status) VALUES (?, ?)",
                    (file_name, status),
                )
                log_event(con, file_name, "seen", None, f"sync: first seen as {status}")
            elif row[0] != status:
                # Folder location is truth for where the file is.
                # running is the only in-memory state not on disk; a file
                # back in the queue after a run means it was returned.
                cur.execute(
                    "UPDATE tasks SET status=? WHERE file_name=?", (status, file_name)
                )
                log_event(con, file_name, "moved", None, f"sync: {row[0]} -> {status}")
        con.commit()
        print(f"OK sync: {len(found)} task files on disk")
        for file_name, status in sorted(found.items()):
            print(f"  {status:7} {file_name}")
    finally:
        con.close()


def cmd_list(_args):
    con = connect()
    try:
        rows = con.execute(
            "SELECT file_name, status, agent, attempts, claimed_at, finished_at "
            "FROM tasks ORDER BY status, file_name"
        ).fetchall()
        if not rows:
            print("empty - run: python tasks_db.py sync")
            return
        for file_name, status, agent, attempts, claimed_at, finished_at in rows:
            print(f"{status:7} {file_name}  agent={agent or '-'} attempts={attempts}")
    finally:
        con.close()


def cmd_claim(args):
    con = connect()
    try:
        con.execute("BEGIN IMMEDIATE")
        row = con.execute(
            "SELECT file_name FROM tasks WHERE status='queued' "
            "ORDER BY file_name LIMIT 1"
        ).fetchone()
        if row is None:
            con.rollback()
            print("NONE")
            return
        file_name = row[0]
        con.execute(
            "UPDATE tasks SET status='running', agent=?, "
            "claimed_at=datetime('now'), started_at=datetime('now'), "
            "attempts=attempts+1 WHERE file_name=? AND status='queued'",
            (args.agent, file_name),
        )
        if con.execute("SELECT changes()").fetchone()[0] != 1:
            con.rollback()
            print("NONE")
            return
        log_event(con, file_name, "claimed", args.agent, "claim: queued -> running")
        con.commit()
        print(file_name)
    finally:
        con.close()


def cmd_set_status(args):
    if args.status not in STATUSES:
        print(f"invalid status: {args.status}", file=sys.stderr)
        sys.exit(2)
    con = connect()
    try:
        con.execute("BEGIN IMMEDIATE")
        row = con.execute(
            "SELECT status FROM tasks WHERE file_name=?", (args.file,)
        ).fetchone()
        if row is None:
            con.rollback()
            print(f"not in DB: {args.file} - run sync first", file=sys.stderr)
            sys.exit(1)
        old = row[0]
        extra = ""
        if args.status in ("done", "failed"):
            extra = ", finished_at=datetime('now')"
        if args.status == "done":
            extra += ", review_result='approved'"
        con.execute(
            f"UPDATE tasks SET status=?, agent=COALESCE(?, agent){extra} "
            "WHERE file_name=?",
            (args.status, args.agent, args.file),
        )
        if args.detail:
            con.execute(
                "UPDATE tasks SET last_error=? WHERE file_name=?",
                (args.detail, args.file),
            )
        log_event(
            con, args.file, "status", args.agent, f"{old} -> {args.status}" + (f": {args.detail}" if args.detail else "")
        )
        con.commit()
        print(f"OK {args.file}: {old} -> {args.status}")
    finally:
        con.close()


def cmd_history(args):
    con = connect()
    try:
        rows = con.execute(
            "SELECT created_at, event, agent, detail FROM events "
            "WHERE file_name=? ORDER BY id",
            (args.file,),
        ).fetchall()
        if not rows:
            print(f"no history for {args.file}")
            return
        for created_at, event, agent, detail in rows:
            print(f"{created_at}  {event:8}  {agent or '-':12}  {detail or ''}")
    finally:
        con.close()


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    sub.add_parser("sync")
    sub.add_parser("list")
    p = sub.add_parser("claim")
    p.add_argument("--agent", default=None)
    p = sub.add_parser("set-status")
    p.add_argument("file")
    p.add_argument("status", choices=STATUSES)
    p.add_argument("--agent", default=None)
    p.add_argument("--detail", default=None)
    p = sub.add_parser("history")
    p.add_argument("file")
    args = ap.parse_args()
    {"init": cmd_init, "sync": cmd_sync, "list": cmd_list, "claim": cmd_claim,
     "set-status": cmd_set_status, "history": cmd_history}[args.cmd](args)


if __name__ == "__main__":
    main()
