from models import Application
from storage import load_applications, save_applications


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
            pass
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

if __name__ == "__main__":
    main()
