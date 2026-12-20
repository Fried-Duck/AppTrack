from EZTrack.analytics import count_by_status, response_rate
from EZTrack.models import Application, STATUSES


# With no applications, every status should have a count of 0
def test_empty_list_gives_all_zeros():
    counts = count_by_status([])
    assert counts == {status: 0 for status in STATUSES}


# Each application adds 1 to the count for its own status
def test_counts_each_status():
    apps = [
        Application("Acme", "Developer", status="Applied"),
        Application("Globex", "Analyst", status="Applied"),
        Application("Initech", "Tester", status="Offer"),
    ]
    counts = count_by_status(apps)
    assert counts["Applied"] == 2
    assert counts["Offer"] == 1
    assert counts["Rejected"] == 0


# No applications means nothing to divide by, so the rate is 0.0
def test_response_rate_empty_list():
    assert response_rate([]) == 0.0


# Interested applications haven't been sent yet, so they don't count
def test_response_rate_only_interested():
    apps = [Application("Acme", "Developer")]
    assert response_rate(apps) == 0.0


# One of the two sent applications got a response: 1 / 2 = 50%
def test_response_rate_half():
    apps = [
        Application("Acme", "Developer", status="Applied"),
        Application("Globex", "Analyst", status="Offer"),
    ]
    assert response_rate(apps) == 50.0


# 2 out of 3 is 66.666..., which should be rounded to 1 decimal place
def test_response_rate_is_rounded():
    apps = [
        Application("Acme", "Developer", status="Applied"),
        Application("Globex", "Analyst", status="Interviewing"),
        Application("Initech", "Tester", status="Rejected"),
    ]
    assert response_rate(apps) == 66.7


# 3 out of 4 is 75%, Interested applications should not be counted
def test_response_rate_all_statuses():
    apps = [
        Application("Acme", "Developer", status="Applied"),
        Application("Globex", "Analyst", status="Interviewing"),
        Application("Initech", "Tester", status="Rejected"),
        Application("Google", "CEO", status="Interested"),
        Application("IBM", "Prompter", status="Offer"),
    ]
    assert response_rate(apps) == 75.0


# Expired is a real status, so it gets its own count
def test_counts_expired():
    apps = [
        Application("Acme", "Developer", status="Expired"),
        Application("Globex", "Analyst", status="Expired"),
        Application("Initech", "Tester", status="Applied"),
    ]
    counts = count_by_status(apps)
    assert counts["Expired"] == 2
    assert counts["Applied"] == 1


# Expired applications were never sent, so they are left out of the rate
def test_response_rate_ignores_expired():
    apps = [
        Application("Acme", "Developer", status="Applied"),
        Application("Globex", "Analyst", status="Offer"),
        Application("Initech", "Tester", status="Expired"),
    ]
    assert response_rate(apps) == 50.0


# Only Expired applications means nothing was sent, so the rate is 0.0
def test_response_rate_only_expired():
    apps = [Application("Acme", "Developer", status="Expired")]
    assert response_rate(apps) == 0.0
