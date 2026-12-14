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


def insert_application(filename, app):
    date_applied = app.date_applied.isoformat()
    if app.deadline:
        deadline = app.deadline.isoformat()
    else:
        deadline = None
    conn = sqlite3.connect(filename)
    conn.execute("""INSERT INTO applications (company,
                 position, status, url, location, date_applied,
                 deadline, notes) VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                 (app.company, app.position, app.status, app.url,
                   app.location, date_applied, deadline,
                   app.notes))
    conn.commit()
    conn.close()