from EZTrack.models import STATUSES


def count_by_status(apps):
    results = {}
    for status in STATUSES:
        results[status] = 0

    for app in apps:
        results[app.status] += 1

    return results


def response_rate(apps):
    results = count_by_status(apps)
    responded = results["Interviewing"] + results["Offer"] + results["Rejected"]

    sent = len(apps) - results["Interested"] - results["Expired"]
    if sent == 0:
        return 0.0
    return round((responded / sent) * 100, 1)
