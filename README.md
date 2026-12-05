# Weekly Study Time Tracker

A simple, menu-driven Python console application that helps a student track weekly study sessions, save them to a CSV file, view study summaries using NumPy and Pandas, and plot charts using Matplotlib.

---

## 1. Program Plan (Phase 1)

### Record Fields
Each study session has three fields:
- **`day`** (`1`–`7`): Day of the week (`1 = Monday`, `2 = Tuesday`, ..., `7 = Sunday`).
- **`subject`** (`str`): Name of the subject studied (for example, `Python`, `Math`, `Databases`).
- **`minutes`** (`int > 0`): Positive whole number of minutes studied.

### Program Structure (`study_tracker.py`)
- **`StudySession` class**: Stores `day`, `subject`, and `minutes` using `__init__`.
- **`add_session()`**: Gets user input, checks for valid values using `if` conditions and `try/except`, and appends a row to `study_log.csv`.
- **`view_sessions()`**: Reads `study_log.csv` with `csv.reader`, creates `StudySession` objects, and displays all saved records.
- **`show_summary()`**: Reads `study_log.csv` with Pandas, converts `minutes` to a NumPy array for total, average, and longest session, and uses `groupby()` for totals by subject and by day.
- **`display_charts()`**: Plots a bar chart (`subject_totals_bar.png`) and a line chart (`daily_totals_line.png`) using Matplotlib with titles and axis labels.
- **`main()`**: Runs a `while True` menu loop with `if/elif/else` options (`1`–`5`).

---

## 2. Setup and Run Instructions

Install the required packages:
```bash
python3 -m pip install -r requirements.txt
```

Run the program:
```bash
python3 study_tracker.py
```

---

## 3. Sample CSV (`study_log.csv`)

Contains 12 sample sessions across 3 subjects (`Python`, `Math`, `Databases`) and 5 days (`1`, `2`, `3`, `5`, `6`):

```csv
day,subject,minutes
1,Python,45
1,Math,40
2,Python,50
2,Databases,35
3,Math,60
3,Databases,45
3,Python,30
5,Python,75
5,Databases,50
6,Python,90
6,Math,55
6,Databases,45
```

### Summary Output
```text
--- Study Time Summary ---
Total study time     : 620 minutes
Average per session  : 51.67 minutes
Longest session      : 90 minutes

Total Minutes by Subject:
  Databases      : 175 min
  Math           : 155 min
  Python         : 290 min

Total Minutes by Day:
  Day 1 (Monday): 85 min
  Day 2 (Tuesday): 85 min
  Day 3 (Wednesday): 135 min
  Day 5 (Friday): 125 min
  Day 6 (Saturday): 190 min
```

---

## 4. Charts (Phase 4)

### Total Study Minutes by Subject
![Total Study Minutes by Subject](subject_totals_bar.png)

### Total Study Minutes by Recorded Day
![Total Study Minutes by Recorded Day](daily_totals_line.png)

---

## 5. Test Results (Phase 5)

### Test 1: Valid Entry and Reload
- **Action**: Selected option `1`, entered Day `4` (Thursday), Subject `Python`, Minutes `55`, exited (`5`), restarted `study_tracker.py`, and selected option `2`.
- **Result**: Printed `Saved: Day 4 (Thursday), Python, 55 minutes`. After restarting, it reported `Loaded 13 saved session(s) from 'study_log.csv'.` and displayed all 13 sessions.

### Test 2: Invalid Minutes Entries
- **Action**: Selected option `1`, entered Day `1`, Subject `Python`, and tried `abc`, `-15`, and `0` for minutes.
- **Result**: Handled each invalid input cleanly with `try/except` and `if` checks:
  - `abc` -> `Error: Please enter a valid whole number.`
  - `-15` -> `Error: Minutes must be a positive whole number.`
  - `0` -> `Error: Minutes must be a positive whole number.`

### Test 3: Missing CSV File
- **Action**: Ran `study_tracker.py` in a folder with no `study_log.csv` and selected options `2`, `3`, and `4`.
- **Result**: Caught `FileNotFoundError` cleanly at startup (`No 'study_log.csv' file found yet. Add a session to create one.`) and printed `Error: 'study_log.csv' not found. Please add a session first.` for all three options.

---

## 6. Two Observations from the Charts

1. **Python Takes the Most Study Time**: In the bar chart, `Python` has the highest total with **290 minutes**, followed by `Databases` (**175 minutes**) and `Math` (**155 minutes**).
2. **Study Time Increases Later in the Week**: In the line chart, study time starts at **85 minutes** on Monday and Tuesday, increases to **135 minutes** on Wednesday and **125 minutes** on Friday, and reaches its highest point on **Saturday (190 minutes)**, while Thursday and Sunday were not recorded.
