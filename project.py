import datetime
import csv
import os
from colorama import init, Fore
import time

# This makes the colored text work on all operating systems (Windows, Mac, Linux)
init(autoreset=True)


def main():
    # Keep showing the menu over and over until the user chooses to exit
    while True:
        print(Fore.CYAN + "\n------ Personal Health Tracker ------")
        print(Fore.YELLOW + "1. Log today's health data")
        print("2. View progress")
        print("3. Delete recent log")
        print("4. Delete whole log")
        print("5. Weekly Summary")
        print("6. Download Report")
        print("7. Exit")
        print("--------------------------------------")

        choice = input(Fore.GREEN + "Choose an option (1/2/3/4/5/6/7): ")

        if choice == "1":
            data = log_health_data()
            # Only save if the user entered valid data (no invalid sleep hours etc.)
            if data is not None:
                log_to_csv(data)
        elif choice == "2":
            view_progress()
        elif choice == "3":
            delete_recent_log()
        elif choice == "4":
            delete_whole_log()
        elif choice == "5":
            weekly_summary()
        elif choice == "6":
            export_data()
        elif choice == "7":
            print(Fore.MAGENTA + "\nGoodbye!")
            break  # Stops the loop and closes the program
        else:
            print(Fore.RED + "\nInvalid choice. Please try again.")
        print("--------------------------------------")


def log_health_data(calories=None, steps=None, sleephours=None):
    # Ask the user for their health stats for today
    print(Fore.CYAN + "\n------ Please provide the following information for today: ------")

    if calories is None:
        calories = int(input("Today's Calories: "))
    if steps is None:
        steps = int(input("Today's Steps: "))
    if sleephours is None:
        sleephours = int(input("Hours slept today: "))

    # Make sure the sleep value actually makes sense (you can't sleep -3 hours or 30 hours)
    if sleephours < 0 or sleephours > 24:
        print(Fore.RED + "\nInvalid hours inputted! Please provide a valid number between 0 and 24.")
        return None

    print(Fore.GREEN + "\nYour information has been saved!")
    return [calories, steps, sleephours]


def log_to_csv(data):
    # Grab today's date so we know when this entry was logged
    today = datetime.datetime.now().strftime('%d-%m-%Y')

    # Check if the file already exists so we don't write the header row twice
    file_exists = os.path.exists('logs.csv')

    # Open the file and add the new entry at the bottom (append mode)
    with open('logs.csv', mode='a', newline='') as file:
        writer = csv.writer(file)

        # First time running? Create the column headers
        if not file_exists:
            writer.writerow(['DATE', 'CALORIES', 'STEPS', 'SLEEPHOURS'])

        # Write today's data as a new row
        writer.writerow([today] + data)


def view_progress():
    total_cal = 0
    total_steps = 0
    total_sleep = 0
    count = 0

    try:
        with open('logs.csv', mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Jump past the header row, we don't need it here

            # Go through every logged day and add up the totals
            for row in reader:
                total_cal += int(row[1])
                total_steps += int(row[2])
                total_sleep += float(row[3])
                count += 1

        # Only show stats if there's actually something logged
        if count > 0:
            print(Fore.CYAN + "\n------ View Progress ------")
            print(f"Total Calories: {total_cal}")
            print(f"Average Steps per Day: {total_steps / count:.2f}")
            print(f"Average Sleep Hours per Day: {total_sleep / count:.2f}")
            print("--------------------------------------")
        else:
            print(Fore.RED + "\nNo data available")
            print("--------------------------------------")

    except FileNotFoundError:
        # The log file doesn't exist yet — user hasn't logged anything
        print(Fore.RED + "\nNo data file found. Please log data first.")
        print("--------------------------------------")


def delete_recent_log():
    print(Fore.YELLOW + "\nDeleting the most recent log...")
    time.sleep(1)

    try:
        # Load everything from the file into memory so we can edit it
        with open('logs.csv', mode='r', newline='') as file:
            rows = list(csv.reader(file))

        # If there's only the header row (or nothing), there's nothing to delete
        if len(rows) <= 1:
            print(Fore.RED + "\nNo data to delete.")
            return

        rows.pop()  # Remove the last entry (most recent one)

        # Write everything back to the file, now without the last row
        with open('logs.csv', mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print(Fore.GREEN + "\nThe most recent log entry has been deleted.")
        print("--------------------------------------")

    except FileNotFoundError:
        print(Fore.RED + "\nNo data file found. Please log data first.")
        print("--------------------------------------")


def delete_whole_log():
    print(Fore.YELLOW + "\nDeleting all logs...")
    time.sleep(1)

    try:
        # Overwrite the file with just the header — wipes all entries cleanly
        with open('logs.csv', mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['DATE', 'CALORIES', 'STEPS', 'SLEEPHOURS'])

        print(Fore.GREEN + "\nAll logs have been successfully deleted!")
        print("--------------------------------------")

    except FileNotFoundError:
        print(Fore.RED + "\nNo data file found. Please log data first.")
        print("--------------------------------------")


def export_data():
    print(Fore.YELLOW + "\nExporting data...")
    time.sleep(1)

    try:
        # Read everything from the main log file
        with open('logs.csv', mode='r') as file:
            data = file.readlines()

        # Copy it into a separate export file the user can share or keep as a backup
        with open('export.csv', mode='w') as new_file:
            new_file.writelines(data)

        print(Fore.GREEN + "\nData has been successfully exported to 'export.csv'.")
        print("--------------------------------------")

    except FileNotFoundError:
        print(Fore.RED + "\nNo data file found. Please log data first.")
        print("--------------------------------------")


def weekly_summary():
    print(Fore.YELLOW + "\nGenerating weekly summary...")
    time.sleep(1)

    # Figure out today's date and what date 7 days ago was
    today = datetime.datetime.now().strftime('%d-%m-%Y')
    seven_days_ago = (datetime.datetime.now() - datetime.timedelta(days=7)).strftime('%d-%m-%Y')

    try:
        with open('logs.csv', mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip the header row

            total_steps = 0
            total_calories = 0
            total_sleep = 0
            count = 0

            for row in reader:
                # Only include rows that fall within the last 7 days
                if seven_days_ago <= row[0] <= today:
                    total_steps += int(row[2])
                    total_calories += int(row[1])
                    total_sleep += float(row[3])
                    count += 1

        if count > 0:
            print(Fore.CYAN + f"\n------ Weekly Summary from {seven_days_ago} to {today} ------")
            print(f"Total Steps: {total_steps}")
            print(f"Total Calories: {total_calories}")
            print(f"Total Sleep Hours: {total_sleep}")
            print(f"Average Steps per Day: {total_steps / count:.2f}")
            print(f"Average Calories per Day: {total_calories / count:.2f}")
            print(f"Average Sleep Hours per Day: {total_sleep / count:.2f}")
            print("--------------------------------------")
        else:
            # User might have data but none from the past week
            print(Fore.RED + "\nNo data available for the last 7 days.")
            print("--------------------------------------")

    except FileNotFoundError:
        print(Fore.RED + "\nNo data file found. Please log data first.")
        print("--------------------------------------")


# This is the starting point — when you run the file, this kicks everything off
if __name__ == "__main__":
    main()
