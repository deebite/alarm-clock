import threading
from datetime import datetime

from alarm_manager import AlarmManager

VALID_DAYS = {"MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"}


def create_alarm(manager):

    time_input = input("Enter alarm time (HH:MM): ")

    try:

        alarm_time = datetime.strptime(time_input, "%H:%M").time()

    except ValueError:

        print("Invalid time format." " Please use HH:MM.")

        return

    days_input = input("Enter days " "(MON,TUE,WED...): ")

    days = [day.strip().upper() for day in days_input.split(",")]

    invalid_days = [day for day in days if day not in VALID_DAYS]

    if invalid_days:

        print(f"Invalid day(s): " f"{invalid_days}")

        return

    message = input("Enter reminder message: ")

    manager.add_alarm(alarm_time, days, message)


def delete_alarm(manager):

    try:

        alarm_id = int(input("Enter Alarm ID " "to delete: "))

        manager.delete_alarm(alarm_id)

    except ValueError:

        print("Alarm ID must be numeric.")


def main():

    manager = AlarmManager()

    alarm_thread = threading.Thread(target=manager.check_alarms, daemon=True)

    alarm_thread.start()

    while True:

        print("\n")
        print("=" * 40)
        print("Alarm Clock")
        print("=" * 40)

        print("1. Create Alarm")
        print("2. View Alarms")
        print("3. Delete Alarm")
        print("4. Exit")

        choice = input("\nChoose option: ")

        if choice == "1":

            create_alarm(manager)

        elif choice == "2":

            manager.list_alarms()

        elif choice == "3":

            delete_alarm(manager)

        elif choice == "4":

            print("\nThank you for using " "Alarm Clock.")

            break

        else:

            print("\nInvalid option.")


if __name__ == "__main__":
    main()
