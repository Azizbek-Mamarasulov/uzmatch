"""Find a city by either script and keep every original spelling."""

import sqlite3

from uzmatch import search_key


def main() -> None:
    names = ["Qo‘qon", "Қўқон", "Qarshi", "Тошкент"]
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE places (name TEXT, lookup_key TEXT)")
        db.execute("CREATE INDEX places_key ON places (lookup_key)")
        db.executemany(
            "INSERT INTO places VALUES (?, ?)",
            ((name, search_key(name, loose=True)) for name in names),
        )
        query = "qoqon"
        rows = db.execute(
            "SELECT name FROM places WHERE lookup_key = ? ORDER BY rowid",
            (search_key(query, loose=True),),
        )
        for (name,) in rows:
            print(name)
    finally:
        db.close()


if __name__ == "__main__":
    main()
