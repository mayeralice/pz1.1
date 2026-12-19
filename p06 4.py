import sqlite3
from contextlib import closing


def init_db(db_path):
    with closing(sqlite3.connect(db_path)) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                seat TEXT PRIMARY KEY,
                name TEXT NOT NULL
            )
        """)
        con.execute("DELETE FROM tickets")
        con.execute("INSERT INTO tickets VALUES ('A1', 'Капитан')")
        con.commit()