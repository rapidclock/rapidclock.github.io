"""Export the SQLite lab's synthetic evidence for the browser exercises."""
import json
import sqlite3
import sys
from contextlib import closing

from page_program import ROOT, write_or_check

sys.path.insert(0, str(ROOT / "assets/labs"))
import harbor


def export():
    with closing(harbor.database()) as db:
        db.row_factory = sqlite3.Row
        events = db.execute("""
            SELECT e.id, at, arrived, actor, device, action, result, sid,
                   object, bytes_sent
            FROM events e LEFT JOIN effects f ON e.id=f.event
            ORDER BY at, e.id
        """)
        rows = [dict(event) for event in events]
        jobs = [list(row) for row in db.execute(
            "SELECT job, records, approved, incident FROM samples ORDER BY job"
        )]
    lines = ["// Generated from assets/labs/harbor.py by scripts/export_harbor.py."]
    for name, values in [("events", rows), ("jobs", jobs)]:
        lines.append(f"export const {name} = [")
        lines.extend(f"  {json.dumps(value)}," for value in values)
        lines.append("];")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(write_or_check(ROOT / "assets/js/viz/harbor-data.js", export(),
                            "scripts/export_harbor.py"))
