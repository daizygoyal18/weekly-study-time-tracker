import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "study_log.csv"

DAY_NAMES = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}


class StudySession:
    """Represents one study session."""

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes


def add_session():
    print("\n--- Add a Study Session ---")
    print("Days: 1=Mon, 2=Tue, 3=Wed, 4=Thu, 5=Fri, 6=Sat, 7=Sun")

    try:
        day = int(input("Enter day (1-7): "))
        if day < 1 or day > 7:
            print("Error: Day must be between 1 and 7.")
            return

        subject = input("Enter subject: ").strip()
        if subject == "":
            print("Error: Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied (positive whole number): "))
        if minutes <= 0:
            print("Error: Minutes must be a positive whole number.")
            return
    except ValueError:
        print("Error: Please enter a valid whole number.")
        return

    session = StudySession(day, subject, minutes)
    file_exists = os.path.exists(FILE_NAME) and os.path.getsize(FILE_NAME) > 0

    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["day", "subject", "minutes"])
            writer.writerow([session.day, session.subject, session.minutes])
        print(f"Saved: Day {session.day} ({DAY_NAMES[session.day]}), {session.subject}, {session.minutes} minutes")
    except OSError as error:
        print(f"Error saving session: {error}")


def view_sessions():
    print("\n--- Saved Study Sessions ---")
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            header = next(reader, None)

            sessions = []
            for row in reader:
                if len(row) == 3:
                    session = StudySession(int(row[0]), row[1], int(row[2]))
                    sessions.append(session)

        if len(sessions) == 0:
            print("No study sessions saved yet.")
            return

        print(f"{'No.':<4} {'Day':<15} {'Subject':<15} {'Minutes'}")
        print("-" * 46)
        for i, s in enumerate(sessions, start=1):
            day_text = f"{s.day} ({DAY_NAMES[s.day]})"
            print(f"{i:<4} {day_text:<15} {s.subject:<15} {s.minutes} min")
        print(f"\nTotal saved sessions: {len(sessions)}")
    except FileNotFoundError:
        print(f"Error: '{FILE_NAME}' not found. Please add a session first.")
    except ValueError:
        print("Error: Invalid data found in the CSV file.")


def show_summary():
    print("\n--- Study Time Summary ---")
    try:
        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("The CSV file is empty. Add a session first.")
            return

        minutes_array = np.array(df["minutes"])
        total_time = int(np.sum(minutes_array))
        average_time = float(np.mean(minutes_array))
        longest_session = int(np.max(minutes_array))

        print(f"Total study time     : {total_time} minutes")
        print(f"Average per session  : {average_time:.2f} minutes")
        print(f"Longest session      : {longest_session} minutes")

        print("\nTotal Minutes by Subject:")
        subject_totals = df.groupby("subject")["minutes"].sum()
        for subject, total in subject_totals.items():
            print(f"  {subject:<15}: {int(total)} min")

        print("\nTotal Minutes by Day:")
        day_totals = df.groupby("day")["minutes"].sum().sort_index()
        for day, total in day_totals.items():
            print(f"  Day {int(day)} ({DAY_NAMES[int(day)]}): {int(total)} min")
    except FileNotFoundError:
        print(f"Error: '{FILE_NAME}' not found. Please add a session first.")
    except pd.errors.EmptyDataError:
        print("Error: The CSV file is empty.")
    except Exception as error:
        print(f"Error creating summary: {error}")


def display_charts():
    print("\n--- Displaying Charts ---")
    try:
        df = pd.read_csv(FILE_NAME)
        if df.empty:
            print("The CSV file is empty. Add a session first.")
            return

        # Bar chart: total minutes by subject
        subject_totals = df.groupby("subject")["minutes"].sum()
        plt.figure(figsize=(7, 4.5))
        plt.bar(subject_totals.index, subject_totals.values, color="steelblue")
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.tight_layout()
        plt.savefig("subject_totals_bar.png")
        plt.show()
        plt.close()

        # Line chart: total minutes by recorded day in day order
        day_totals = df.groupby("day")["minutes"].sum().sort_index()
        day_labels = [f"{int(d)} ({DAY_NAMES[int(d)][:3]})" for d in day_totals.index]

        plt.figure(figsize=(7, 4.5))
        plt.plot(day_labels, day_totals.values, marker="o", color="darkorange", linewidth=2)
        plt.title("Total Study Minutes by Recorded Day")
        plt.xlabel("Day of Week")
        plt.ylabel("Total Minutes")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.savefig("daily_totals_line.png")
        plt.show()
        plt.close()

        print("Charts saved as 'subject_totals_bar.png' and 'daily_totals_line.png'.")
    except FileNotFoundError:
        print(f"Error: '{FILE_NAME}' not found. Please add a session first.")
    except pd.errors.EmptyDataError:
        print("Error: The CSV file is empty.")
    except Exception as error:
        print(f"Error creating charts: {error}")


def show_menu():
    print("\n=== Weekly Study Time Tracker ===")
    print("1. Add a session")
    print("2. View saved sessions")
    print("3. Show summary")
    print("4. Display charts")
    print("5. Exit")


def main():
    print("Welcome to Weekly Study Time Tracker!")
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)
            count = sum(1 for row in reader if len(row) == 3)
        print(f"Loaded {count} saved session(s) from '{FILE_NAME}'.")
    except FileNotFoundError:
        print(f"No '{FILE_NAME}' file found yet. Add a session to create one.")

    while True:
        show_menu()
        try:
            choice = input("Enter your choice (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()
