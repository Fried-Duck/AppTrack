from EzTrack.models import Application, STATUSES
from EzTrack.database import create_table, insert_application, load_applications, update_status_in_db

DB_FILE = "applications.db"


def main():
    # Make sure the table exists, then read the saved applications
    create_table(DB_FILE)
    apps = load_applications(DB_FILE)

    while True:
        print("1. Add Application\n"
              "2. List Applications\n"
              "3. Update Status\n"
              "4. Quit")

        choice = input("Choose: ")
        print()

        if choice == "1":
            company = input("Enter company name: ")
            position = input("Enter position name: ")
            try:
                app = add_application(apps, company, position)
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
        elif choice == "4":
            break
        else:
            print("Select a valid option\n")


def add_application(apps, company, position):
    app = Application(company, position)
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


def update_status(apps, number, new_status):
    if new_status not in STATUSES:
        raise ValueError(f"Status must be one of {STATUSES}, got {new_status!r}")
    if number >= 1 and number <= len(apps):
        apps[number - 1].status = new_status
    else:
        raise ValueError(f"Number must be 1-{len(apps)}")
    


if __name__ == "__main__":
    main()
