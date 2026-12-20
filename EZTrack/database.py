import sqlite3
from datetime import date

from EZTrack.models import Application, STATUSES


def create_table(filename):
    conn = sqlite3.connect(filename)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY,
            company TEXT NOT NULL,
            position TEXT NOT NULL,
            status TEXT NOT NULL,
            url TEXT,
            location TEXT,
            date_applied TEXT,
            deadline TEXT,
            notes TEXT
        )
    """)
    conn.commit()
    conn.close()


def insert_application(filename, app):
    date_applied = app.date_applied.isoformat()
    if app.deadline:
        deadline = app.deadline.isoformat()
    else:
        deadline = None
    conn = sqlite3.connect(filename)
    conn.execute(
        """
        INSERT INTO applications (
            company, position, status, url, location,
            date_applied, deadline, notes
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (app.company, app.position, app.status, app.url,
         app.location, date_applied, deadline, app.notes),
    )
    conn.commit()
    conn.close()


def load_applications(filename):
    apps = []
    conn = sqlite3.connect(filename)
    rows = conn.execute("""
        SELECT company, position, status, url, location,
               date_applied, deadline, notes, id
        FROM applications
        ORDER BY id
    """).fetchall()
    conn.close()
    for row in rows:
        if row[6]:
            deadline = date.fromisoformat(row[6])
        else:
            deadline = None
        apps.append(Application(
            company=row[0],
            position=row[1],
            url=row[3],
            location=row[4],
            date_applied=date.fromisoformat(row[5]),
            deadline=deadline,
            status=row[2],
            notes=row[7],
            id=row[8],
        ))
    return apps


def update_status_in_db(filename, app_id, new_status):
    if new_status not in STATUSES:
        raise ValueError(f"Status must be one of {STATUSES}, got {new_status!r}")
    conn = sqlite3.connect(filename)
    conn.execute(
        """UPDATE applications SET status = ? WHERE id = ?""",
        (new_status, app_id),
    )
    conn.commit()
    conn.close()


def delete_application_in_db(filename, app_id):
    conn = sqlite3.connect(filename)
    conn.execute("DELETE FROM applications WHERE id = ?", (app_id,))
    conn.commit()
    conn.close()
