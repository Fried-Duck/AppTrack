import pytest

from main import add_application, list_applications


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
