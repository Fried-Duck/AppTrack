import sqlite3
from datetime import date

import pytest

from EZTrack.database import (
    create_table,
    delete_application_in_db,
    insert_application,
    load_applications,
    update_status_in_db,
)
from EZTrack.models import Application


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


# Reading with a new connection proves the row was committed
def test_insert_application(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    insert_application(filename, Application("Acme", "Dev"))

    conn = sqlite3.connect(filename)
    rows = conn.execute(
        "SELECT company, position, deadline FROM applications"
    ).fetchall()
    conn.close()

    assert rows == [("Acme", "Dev", None)]


# Dates are stored as text, and an apostrophe must not break the SQL
def test_insert_application_with_deadline(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    app = Application("Joe's", "Runner",
                      date_applied=date(2026, 1, 5), deadline=date(2026, 2, 1))
    insert_application(filename, app)

    conn = sqlite3.connect(filename)
    rows = conn.execute(
        "SELECT company, date_applied, deadline FROM applications"
    ).fetchall()
    conn.close()

    assert rows == [("Joe's", "2026-01-05", "2026-02-01")]


# Round trip: what we insert should be what we load back
def test_load_applications(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    first = Application("Acme", "Dev", status="Applied", url="u", location="l",
                        notes="n", date_applied=date(2026, 1, 5),
                        deadline=date(2026, 2, 1))
    second = Application("Globex", "QA")
    insert_application(filename, first)
    insert_application(filename, second)

    loaded = load_applications(filename)

    assert len(loaded) == 2
    assert loaded[0].to_dict() == first.to_dict()
    assert loaded[1].to_dict() == second.to_dict()
    # to_dict() leaves out the id, so check it separately
    assert [app.id for app in loaded] == [1, 2]


# A new table has no rows
def test_load_applications_empty(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    assert load_applications(filename) == []


# Only the row with the matching id should change
def test_update_status_in_db(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    insert_application(filename, Application("Acme", "Dev"))
    insert_application(filename, Application("Globex", "QA"))

    update_status_in_db(filename, 2, "Offer")

    loaded = load_applications(filename)
    assert loaded[0].status == "Interested"
    assert loaded[1].status == "Offer"


# A bad status is rejected before anything is written
def test_update_status_in_db_bad_status(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    insert_application(filename, Application("Acme", "Dev"))

    with pytest.raises(ValueError):
        update_status_in_db(filename, 1, "bad")

    assert load_applications(filename)[0].status == "Interested"


# Only the row with the matching id should be removed
def test_delete_application_in_db(tmp_path):
    filename = tmp_path / "test.db"
    create_table(filename)
    insert_application(filename, Application("Acme", "Dev"))
    insert_application(filename, Application("Globex", "QA"))

    delete_application_in_db(filename, 1)

    loaded = load_applications(filename)
    assert len(loaded) == 1
    assert loaded[0].company == "Globex"
