import sqlite3

def create_table(filename):
    conn = sqlite3.connect(filename)
    conn.execute("""CREATE TABLE IF NOT EXISTS applications(
                 id INTEGER PRIMARY KEY,
                 company TEXT NOT NULL,
                 position TEXT NOT NULL,
                 status TEXT NOT NULL,
                 url TEXT,
                 location TEXT,
                 date_applied TEXT,
                 deadline TEXT,
                 notes TEXT)""")
    conn.commit()
    conn.close()