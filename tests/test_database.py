import sqlite3

from EzTrack.database import create_table


# The table should exist after create_table runs
def test_create_table(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)

    conn = sqlite3.connect(filename)
    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table'"
    ).fetchall()
    conn.close()

    assert tables == [("applications",)]


# It runs every time the program starts, so a second call must not fail
def test_create_table_twice(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    create_table(filename)
