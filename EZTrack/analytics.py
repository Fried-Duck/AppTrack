from EZTrack.models import STATUSES


def count_by_status(apps):
    results = {}
    for status in STATUSES:
        results[status] = 0

    for app in apps:
        results[app.status] += 1
    
    return results


