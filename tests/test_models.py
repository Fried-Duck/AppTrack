from datetime import date
import pytest
from EzTrack.models import Application


def test_default():
    app = Application("Joe's", "Runner")
    assert app.status == "Interested"


def test_default_date_is_today():
    app = Application("Acme", "Dev")
    assert app.date_applied == date.today()


def test_explicit_date_is_kept():
    app = Application("Acme", "Dev", date_applied=date(2026, 1, 5))
    assert app.date_applied == date(2026, 1, 5)


def test_empty_company_rejected():
    with pytest.raises(ValueError):
        Application("", "Dev")


def test_blank_position_rejected():
    with pytest.raises(ValueError):
        Application("Acme", "   ")


def test_bad_status_rejected():
    with pytest.raises(ValueError):
        Application("Acme", "Dev", status="Ghosted")


def test_applied_is_active():
    app = Application("Acme", "Dev", status="Applied")
    assert app.is_active() is True


def test_rejected_is_not_active():
    app = Application("Acme", "Dev", status="Rejected")
    assert app.is_active() is False


def test_repr():
    app = Application("Acme", "Dev")
    assert repr(app) == "Application(company='Acme', position='Dev', status='Interested')"


def test_to_dict_has_company_and_status():
    app = Application("Acme", "Dev", status="Offer")
    data = app.to_dict()
    assert data["Company"] == "Acme"
    assert data["Status"] == "Offer"
