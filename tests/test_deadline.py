from datetime import date

from EZTrack.deadline import find_expired
from EZTrack.models import Application

# A fixed "today" so the tests don't depend on the real date
TODAY = date(2026, 1, 10)


# An Interested application whose deadline is today has expired
def test_deadline_today_is_expired():
    app = Application("Acme", "Dev", deadline=TODAY)
    assert find_expired([app], TODAY) == [app]


# A deadline in the past is also expired, in case a day was missed
def test_deadline_before_today_is_expired():
    app = Application("Acme", "Dev", deadline=date(2026, 1, 9))
    assert find_expired([app], TODAY) == [app]


# A deadline that hasn't arrived yet is left alone
def test_deadline_after_today_is_not_expired():
    app = Application("Acme", "Dev", deadline=date(2026, 1, 11))
    assert find_expired([app], TODAY) == []


# No deadline means nothing to compare, so it must not crash or expire
def test_no_deadline_is_not_expired():
    app = Application("Acme", "Dev")
    assert find_expired([app], TODAY) == []


# Only Interested applications expire; ones already applied to are kept
def test_other_statuses_are_not_expired():
    applied = Application("Acme", "Dev", status="Applied", deadline=TODAY)
    expired = Application("Globex", "QA", status="Expired", deadline=TODAY)
    assert find_expired([applied, expired], TODAY) == []


# Only the matching applications come back, in their original order
def test_returns_only_the_expired_ones():
    first = Application("Acme", "Dev", deadline=TODAY)
    later = Application("Globex", "QA", deadline=date(2026, 2, 1))
    second = Application("Initech", "Test", deadline=date(2026, 1, 1))
    assert find_expired([first, later, second], TODAY) == [first, second]


# No applications means nothing expired
def test_empty_list():
    assert find_expired([], TODAY) == []
