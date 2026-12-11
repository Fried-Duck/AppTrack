import csv
from datetime import date
from models import Application

FIELDNAMES = ["Company", "Position", "Status", "URL", "Location", "DateApplied", "Deadline", "Notes"]

def save_applications(apps, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames = FIELDNAMES)
        writer.writeheader()
        for app in apps:
            writer.writerow(app.to_dict())


def load_applications(filename):
    lst = []
    with open(filename, "r", newline="") as f:
        reader = csv.DictReader(f, fieldnames = FIELDNAMES)
        for row in reader:
            lst.append(Application())