import pytest

from main import add_application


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
