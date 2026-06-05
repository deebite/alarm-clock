import time
from datetime import datetime

from alarm import Alarm


class AlarmManager:

    def __init__(self):
        self.alarms = []
        self.next_alarm_id = 1
        self.triggered_today = set()

    def add_alarm(self, alarm_time, days, message):

        alarm = Alarm(
            id=self.next_alarm_id, alarm_time=alarm_time, days=days, message=message
        )

        self.alarms.append(alarm)

        print(f"\n✅ Alarm created successfully." f" Alarm ID: {alarm.id}")

        self.next_alarm_id += 1

    def list_alarms(self):

        if not self.alarms:
            print("\nNo alarms configured.")
            return

        print("\nConfigured Alarms")
        print("-" * 80)

        for alarm in self.alarms:

            print(
                f"ID: {alarm.id} | "
                f"Time: {alarm.alarm_time.strftime('%H:%M')} | "
                f"Days: {','.join(alarm.days)} | "
                f"Message: {alarm.message}"
            )

    def delete_alarm(self, alarm_id):

        for alarm in self.alarms:

            if alarm.id == alarm_id:

                print("\nAlarm Details")
                print("-" * 50)

                print(f"ID      : {alarm.id}")
                print(f"Time    : " f"{alarm.alarm_time.strftime('%H:%M')}")
                print(f"Days    : " f"{','.join(alarm.days)}")
                print(f"Message : " f"{alarm.message}")

                confirmation = (
                    input("\nAre you sure you want to " "delete this alarm? (Y/N): ")
                    .strip()
                    .upper()
                )

                if confirmation == "Y":

                    self.alarms.remove(alarm)

                    print(f"\n✅ Alarm {alarm_id} " f"deleted successfully.")

                else:

                    print("\nDelete operation cancelled.")

                return

        print(f"\nAlarm {alarm_id} not found.")

    def trigger_alarm(self, alarm):

        print("\n")
        print("=" * 60)
        print("🔔 ALARM 🔔")
        print(f"Time     : " f"{alarm.alarm_time.strftime('%H:%M')}")
        print(f"Reminder : " f"{alarm.message}")
        print("=" * 60)

    def check_alarms(self):

        while True:

            current_time = datetime.now()

            current_day = current_time.strftime("%a").upper()

            current_time_str = current_time.strftime("%H:%M")

            for alarm in self.alarms:

                alarm_time_str = alarm.alarm_time.strftime("%H:%M")

                alarm_key = (alarm.id, current_time.date())

                if (
                    alarm.active
                    and current_day in alarm.days
                    and current_time_str == alarm_time_str
                    and alarm_key not in self.triggered_today
                ):

                    self.trigger_alarm(alarm)

                    self.triggered_today.add(alarm_key)

            time.sleep(1)
