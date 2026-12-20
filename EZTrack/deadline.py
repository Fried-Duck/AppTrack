def find_expired(apps, today):
    expired = []
    for app in apps:
        if app.deadline:
            if app.deadline <= today and app.status == "Interested":
                expired.append(app)
    return expired
