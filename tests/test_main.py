from datetime import date

import pytest

from main import (
    add_application,
    cleanup_filename,
    describe_application,
    list_applications,
    parse_date,
    summarize_applications,
    update_status,
)


# A valid application is added to the list and also returned
def test_add_application_appends_to_list():
    apps = []
    app = add_application(apps, "Acme", "Dev")
    assert len(apps) == 1
    assert apps[0] is app
    assert app.company == "Acme"
    assert app.position == "Dev"


# A blank company is rejected, and the list is left unchanged
def test_add_application_blank_company_adds_nothing():
    apps = []
    with pytest.raises(ValueError):
        add_application(apps, "   ", "Dev")
    assert apps == []


# Each application becomes one numbered line, starting at 1
def test_list_applications_numbers_each_line():
    apps = []
    add_application(apps, "Acme", "Dev")
    add_application(apps, "Globex", "QA")
    assert list_applications(apps) == [
        "1. Dev at Acme (Interested)",
        "2. QA at Globex (Interested)",
    ]


# No applications means no lines
def test_list_applications_empty():
    assert list_applications([]) == []


# Numbers shown to the user start at 1, so 2 means the second application
def test_update_status_changes_only_that_application():
    apps = []
    add_application(apps, "Acme", "Dev")
    add_application(apps, "Globex", "QA")
    update_status(apps, 2, "Offer")
    assert apps[0].status == "Interested"
    assert apps[1].status == "Offer"


# Out-of-range numbers are rejected, including 0 (apps[-1] would be the last one)
@pytest.mark.parametrize("number", [0, 2, -1])
def test_update_status_bad_number(number):
    apps = []
    add_application(apps, "Acme", "Dev")
    with pytest.raises(ValueError):
        update_status(apps, number, "Offer")
    assert apps[0].status == "Interested"


def test_update_status_bad_status():
    apps = []
    add_application(apps, "Acme", "Dev")
    with pytest.raises(ValueError):
        update_status(apps, 1, "Ghosted")
    assert apps[0].status == "Interested"


def test_add_application_with_details():
    details = {"location": "Austin", "deadline": date(2027, 1, 5)}
    app = add_application([], "Acme", "Dev", **details)
    assert app.location == "Austin"
    assert app.deadline == date(2027, 1, 5)


def test_parse_date():
    assert parse_date("2027-01-05") == date(2027, 1, 5)
    assert parse_date("   ") is None


def test_parse_date_bad_text():
    with pytest.raises(ValueError):
        parse_date("01/05/2027")


# Filled fields show their value, empty ones show a dash
def test_describe_application():
    app = add_application(
        [], "Acme", "Dev", location="Austin", date_applied=date(2026, 1, 5)
    )
    lines = describe_application(app)
    assert "Company: Acme" in lines
    assert "Location: Austin" in lines
    assert "DateApplied: 2026-01-05" in lines
    assert "Notes: -" in lines
    assert "Deadline: -" in lines


# One line per status, then the response rate (1 of 2 sent = 50.0%)
def test_summarize_applications():
    apps = []
    add_application(apps, "Acme", "Dev", status="Applied")
    add_application(apps, "Globex", "QA", status="Offer")
    assert summarize_applications(apps) == [
        "Interested: 0",
        "Applied: 1",
        "Interviewing: 0",
        "Offer: 1",
        "Rejected: 0",
        "Expired: 0",
        "Response rate: 50.0%",
    ]


# Expired applications are counted on their own line and left out of the rate
def test_summarize_applications_with_expired():
    apps = []
    add_application(apps, "Acme", "Dev", status="Offer")
    add_application(apps, "Globex", "QA", status="Expired")
    lines = summarize_applications(apps)
    assert "Expired: 1" in lines
    assert "Response rate: 100.0%" in lines


# Blank input (or only spaces) falls back to the default file name
@pytest.mark.parametrize("text", ["", "   "])
def test_cleanup_filename_blank_uses_default(text):
    assert cleanup_filename(text) == "applications.csv"


# A name without .csv gets it added
def test_cleanup_filename_adds_extension():
    assert cleanup_filename("jobs") == "jobs.csv"


# Spaces around the name are removed, and .csv is not added twice
@pytest.mark.parametrize("text", ["jobs.csv", "  jobs.csv  "])
def test_cleanup_filename_keeps_existing_extension(text):
    assert cleanup_filename(text) == "jobs.csv"


# The extension check ignores upper/lower case
def test_cleanup_filename_extension_any_case():
    assert cleanup_filename("JOBS.CSV") == "JOBS.CSV"
