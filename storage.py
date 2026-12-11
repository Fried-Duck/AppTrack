import csv


def save_applications(apps, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Company", "Position", "Status", "URL", "Location", "DateApplied", "Deadline", "Notes"])
        writer.writeheader()
        for app in apps:
            writer.writerow(app.to_dict())


def load_applications(filename):
    with open(filename, "r", )