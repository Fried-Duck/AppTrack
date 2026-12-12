from EzTrack.models import Application, STATUSES
from EzTrack.storage import load_applications, save_applications


def main():
    apps = load_applications("applications.csv")

    while True:
        print("1. Add Application\n"
              "2. List Applications\n"
              "3. Update Status\n"
              "4. Quit")
        
        choice = input("Choose: ")
        print()
        
        if choice == '1':
            company = input("Enter company name: ")
            position = input("Enter position name: ")
            try:
                add_application(apps, company, position)
            except ValueError as error:
                print(error)
            else:
                save_applications(apps, "applications.csv")
                print("Application successfully added")
        elif choice == "2":
            if not apps:
                print("No Applications Yet")
            else:
                for line in list_applications(apps):
                    print(line)
        elif choice == "3":
            if not apps:
                print("No applications yet")
            else:
                num = input("Enter application number: ")
                new_status = input("Enter new status: ")
                try:
                    update_status(apps, int(num), new_status)
                except ValueError as error:
                    print(error)
                else:
                    save_applications(apps, "applications.csv")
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
