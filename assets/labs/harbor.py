"""Harbor security lab. Python 3.9+, standard library. Synthetic records only.

Run python3 harbor.py for the table names and columns. Pass a table name
or a SELECT in quotes. Each run builds a fresh in-memory SQLite database.
"""
import argparse
import sqlite3

# All times are UTC on one exercise day. "sid" is a log correlation label,
# never a session cookie. "arrived" is when the collector received the row.
EVENTS = """
e01 08:50 08:50 id lea laptop login ok a1
e02 08:52 08:52 app lea laptop receipt ok a1
e03 08:56 08:56 id tom desk login fail -
e04 08:57 08:57 id tom desk login fail -
e05 08:58 08:58 id tom desk login ok t1
e06 09:00 09:00 mail lea laptop delivered ok -
e07 09:01 09:01 id lea new login fail -
e08 09:02 09:02 id lea new login fail -
e09 09:03 09:07 id lea new login ok a2
e10 09:04 09:04 mail lea new forward ok a2
e11 09:05 09:05 app lea new export denied a2
e12 09:06 09:06 app lea new receipt ok a2
e13 09:07 09:07 id ops admin revoke ok a2
e14 09:08 09:08 app lea new receipt denied a2
e15 09:09 09:09 mail rule7 server forward ok -
e16 09:10 09:10 id mia kiosk login fail -
e17 09:13 09:13 id mia kiosk login fail -
e18 09:19 09:19 id mia kiosk login ok m1
e19 09:20 09:20 app mia kiosk receipt ok m1
e20 09:21 09:21 app lea laptop receipt ok a1
"""

TABLES = {
    "events": ("id, at, arrived, source, actor, device, action, result, sid",
               [row.split() for row in EVENTS.strip().splitlines()]),
    "effects": ("event, object, destination, bytes_sent INTEGER", [
        ("e02", "R4", "laptop", 1200), ("e10", "rule7", "outside", 0),
        ("e11", "all", "new", 0), ("e12", "R4", "new", 1200),
        ("e14", "R4", "new", 0), ("e15", "M8", "outside", 800),
        ("e19", "R9", "kiosk", 900), ("e20", "R4", "laptop", 1200),
    ]),
    "assets": ("host, owner, zone, version, seen", [
        ("web", "store", "edge", "2.3", "today"),
        ("files", "office", "private", "2.4", "today"),
        ("kiosk", "sales", "guest", "2.2", "month-ago"),
        ("preview", None, "edge", "2.3", "today"),
        ("vault", "backup", "recovery", "2.4", "today"),
    ]),
    "flows": ("src, dst, port INTEGER, verdict, sent INTEGER", [
        ("guest", "web", 443, "allow", 320),
        ("guest", "files", 445, "deny", 0),
        ("web", "files", 445, "allow", 7600),
        ("web", "vault", 443, "deny", 0),
        ("preview", "files", 445, "allow", 120),
        ("desk", "files", 445, "allow", 3200),
    ]),
    "grants": ("principal, role, resource, expires", [
        ("lea", "reader", "R4", "18:00"),
        ("mia", "reader", "R9", "18:00"),
        ("tom", "approve", "refund", "10:00"),
        ("tom", "request", "refund", "18:00"),
        ("batch", "write", "archive", "18:00"),
        ("al", "reader", "R4", "08:00"),
    ]),
    "processes": ("host, pid INTEGER, parent INTEGER, image, signer, writes INTEGER", [
        ("desk", 1, 0, "session", "os", 0),
        ("desk", 7, 1, "viewer", "vendor", 1),
        ("desk", 9, 7, "worker", "unknown", 380),
        ("desk", 11, 1, "backup", "vendor", 440),
        ("web", 7, 1, "shop", "store", 5),
    ]),
    "samples": ("job, records INTEGER, approved INTEGER, incident INTEGER", [
        ("A", 3, 0, 0), ("B", 12, 0, 0), ("C", 18, 0, 1),
        ("D", 24, 0, 0), ("E", 40, 0, 1), ("F", 80, 1, 0),
        ("G", 110, 1, 0), ("H", 140, 0, 1),
    ]),
}


def database():
    db = sqlite3.connect(":memory:")
    for name, (columns, rows) in TABLES.items():
        db.execute(f"CREATE TABLE {name} ({columns})")
        slots = ", ".join("?" for _ in rows[0])
        db.executemany(f"INSERT INTO {name} VALUES ({slots})", rows)
    db.commit()
    db.execute("PRAGMA query_only = ON")
    return db


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", help="table name or a SELECT")
    args = parser.parse_args()
    if not args.query:
        for name, (columns, rows) in TABLES.items():
            print(f"{name} ({len(rows)} rows)  {columns}")
        return
    query = args.query.strip()
    if query in TABLES:
        query = f"SELECT * FROM {query}"
    if query and query.split()[0].lower() in ("select", "with"):
        db = database()
        try:
            cursor = db.execute(query)
            print(" | ".join(field[0] for field in cursor.description))
            for row in cursor:
                print(" | ".join("NULL" if x is None else str(x) for x in row))
        except sqlite3.Error as error:
            parser.error(str(error))
        finally:
            db.close()
    else:
        parser.error("Give a table name or a SELECT in double quotes.")


if __name__ == "__main__":
    main()
