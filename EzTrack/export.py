import csv
from datetime import date
from EzTrack.models import Application

FIELDNAMES = ["Company", "Position", "Status", "URL", "Location", "DateApplied", "Deadline", "Notes"]

def save_applications(apps, filename):
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames = FIELDNAMES)
            writer.writeheader()
            for app in apps:
                writer.writerow(app.to_dict())

def load_applications(filename):
    # Start with an empty list; each row in the file becomes one Application
    apps = []
    try:
        with open(filename, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                date_applied = date.fromisoformat(row["DateApplied"])
                # An empty Deadline cell means "no deadline", which is None, not a date
                if row["Deadline"]:
                    deadline = date.fromisoformat(row["Deadline"])
                else:
                    deadline = None
                apps.append(Application(
                    company=row["Company"],
                    position=row["Position"],
                    url=row["URL"],
                    location=row["Location"],
                    date_applied=date_applied,
                    deadline=deadline,
                    status=row["Status"],
                    notes=row["Notes"],
                ))
        return apps
    except FileNotFoundError:
        print("No Saved Applications")
        return apps