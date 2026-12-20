from datetime import date

from EZTrack.models import Application, STATUSES
from EZTrack.analytics import count_by_status, response_rate
from EZTrack.deadline import find_expired
from EZTrack.export import save_applications
from EZTrack.database import (
    create_table,
    delete_application_in_db,
    insert_application,
    load_applications,
    update_status_in_db,
)

DB_FILE = "applications.db"


def main():
    # Make sure the table exists, then read the saved applications
    create_table(DB_FILE)
    apps = load_applications(DB_FILE)

    # On startup, expire applications whose deadline has arrived
    expired = expire_applications(DB_FILE, apps, date.today())
    if expired:
        print(f"{len(expired)} application(s) expired:")
        for app in expired:
            print(f"- {app.position} at {app.company}")
        if input("Remove them? (y/n): ").strip().lower() == "y":
            for app in expired:
                delete_application_in_db(DB_FILE, app.id)
            # Reload so the removed applications are gone from the list
            apps = load_applications(DB_FILE)
            print("Removed")
        print()

    while True:
        print(
            "1. Add Application\n"
            "2. List Applications\n"
            "3. Describe Application\n"
            "4. Update Status\n"
            "5. Summary\n"
            "6. Export to CSV\n"
            "7. Quit"
        )

        choice = input("Choose: ")
        print()

        if choice == "1":
            company = input("Enter company name: ")
            position = input("Enter position name: ")

            # Optional fields, keyed by the names Application expects
            print("Press Enter to skip any of the following.")
            details = {
                "url": input("Job posting URL: "),
                "location": input("Location: "),
                "date_applied": input("Date applied (YYYY-MM-DD, blank = today): "),
                "deadline": input("Deadline (YYYY-MM-DD): "),
                "notes": input("Notes: "),
            }
            try:
                # Turn the typed dates into real dates (or None if blank)
                details["date_applied"] = parse_date(details["date_applied"])
                details["deadline"] = parse_date(details["deadline"])
                app = add_application(apps, company, position, **details)
            except ValueError as error:
                print(error)
            else:
                insert_application(DB_FILE, app)
                # Reload so the new application has its database id
                apps = load_applications(DB_FILE)
                print("Application successfully added")
        elif choice == "2":
            if not apps:
                print("No applications yet")
            else:
                for line in list_applications(apps):
                    print(line)
        elif choice == "3":
            if not apps:
                print("No applications yet")
            else:
                # Show the numbers the user can pick from
                for line in list_applications(apps):
                    print(line)
                try:
                    num = int(input("Enter application number: "))
                except ValueError:
                    print(f"Must be a number between 1-{len(apps)}")
                else:
                    if num >= 1 and num <= len(apps):
                        for line in describe_application(apps[num - 1]):
                            print(line)
                    else:
                        print(f"Number must be 1-{len(apps)}")
        elif choice == "4":
            if not apps:
                print("No applications yet")
            else:
                # Show the numbers the user can pick from
                for line in list_applications(apps):
                    print(line)
                num = input("Enter application number: ")
                new_status = input(f"Enter new status {STATUSES}: ")
                try:
                    number = int(num)
                    # Checks the number and status, and updates the list
                    update_status(apps, number, new_status)
                except ValueError as error:
                    print(error)
                else:
                    # The menu number is a list position; the database needs the id
                    update_status_in_db(DB_FILE, apps[number - 1].id, new_status)
                    print("Application status updated")
        elif choice == "5":
            if not apps:
                print("No applications yet")
            else:
                for line in summarize_applications(apps):
                    print(line)
                print()
        elif choice == "6":
            if not apps:
                print("No applications yet")
            else:
                filename = cleanup_filename(input("File name: "))
                try:
                    save_applications(apps, filename)
                except OSError as error:
                    print(f"Could not save the file: {error}")
                else:
                    print(f"Saved application(s) to {filename}")
                print()
        elif choice == "7":
            break
        else:
            print("Select a valid option\n")


def parse_date(text):
    # Blank means "not given"; bad text raises ValueError
    if not text.strip():
        return None
    return date.fromisoformat(text.strip())


def add_application(apps, company, position, **details):
    # **details passes any extra named values on to Application
    app = Application(company, position, **details)
    apps.append(app)
    return app


def list_applications(apps):
    lines = []
    num = 0
    for app in apps:
        num += 1
        line = f"{num}. {app.position} at {app.company} ({app.status})"
        lines.append(line)
    return lines


def describe_application(app):
    lines = []
    for label, value in app.to_dict().items():
        if not value:
            lines.append(f"{label}: -")
        else:
            lines.append(f"{label}: {value}")
    return lines


def summarize_applications(apps):
    # One line per status, then the response rate
    lines = []
    for status, count in count_by_status(apps).items():
        lines.append(f"{status}: {count}")
    lines.append(f"Response rate: {response_rate(apps)}%")
    return lines


def expire_applications(filename, apps, today):
    # Mark each expired application in the list and in the database
    expired = find_expired(apps, today)
    for app in expired:
        app.status = "Expired"
        update_status_in_db(filename, app.id, "Expired")
    return expired


def update_status(apps, number, new_status):
    if new_status not in STATUSES:
        raise ValueError(f"Status must be one of {STATUSES}, got {new_status!r}")
    if number >= 1 and number <= len(apps):
        apps[number - 1].status = new_status
    else:
        raise ValueError(f"Number must be 1-{len(apps)}")


def cleanup_filename(name):
    if name.strip() == "":
        return "applications.csv"
    elif name.strip().lower().endswith(".csv") != True:
        return name.strip() + ".csv"
    else:
        return name.strip()


if __name__ == "__main__":
    main()
