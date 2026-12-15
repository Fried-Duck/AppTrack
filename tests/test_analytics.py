from EZTrack.analytics import count_by_status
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
