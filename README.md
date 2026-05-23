# Personal Health Tracker
#### Video Demo: <[YOUR YOUTUBE URL](https://youtu.be/P8epd_26C9E)>
#### Description:

A simple command-line app that lets you log and track your daily health data — calories, steps, and sleep — all stored locally on your computer.

---

## What It Does

Personal Health Tracker is a terminal-based tool that helps you keep on top of your daily health habits. Every day you can log how many calories you consumed, how many steps you took, and how many hours you slept. The app saves all of this to a file on your computer so you can look back at your progress over time.

---

## Features

- **Log daily data** — Enter your calories, steps, and sleep hours for the day
- **View progress** — See your total calories and your average steps and sleep across all logged days
- **Weekly summary** — Get a breakdown of your stats for the last 7 days
- **Delete recent log** — Made a mistake? Remove the most recent entry
- **Delete all logs** — Wipe everything and start fresh
- **Export data** — Save a copy of your logs to a separate file you can keep or share

---

## Requirements

- Python 3
- colorama

Install the dependencies with:

```
pip install -r requirements.txt
```

---

## How To Run

1. Download or clone the project
2. Open a terminal and navigate to the project folder
3. Run the following command:

```
python project.py
```

4. You'll see a menu — just type the number for what you want to do and press Enter

---

## How It Works

All your data is saved in a file called `logs.csv` that gets created automatically the first time you log an entry. Each row in that file stores the date alongside your calories, steps, and sleep for that day.

If you choose to export your data, a copy is saved to a file called `export.csv` in the same folder.

---

## Example Menu

```
------ Personal Health Tracker ------
1. Log today's health data
2. View progress
3. Delete recent log
4. Delete whole log
5. Weekly Summary
6. Download Report
7. Exit
```

---

## Notes

- Sleep hours must be between 0 and 24 — the app will warn you if you enter something invalid
- The weekly summary only counts entries from the last 7 days
- Your data stays on your own computer — nothing is sent anywhere
