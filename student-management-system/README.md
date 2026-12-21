# Student Management System

A menu-driven Python project for managing student marks and generating academic reports.

## Features

- Admin password gate (password is read from an environment variable).
- Add, view, update, and delete student records.
- Save records persistently in `storage.csv`.
- Generate percentages and grades.
- Find the class topper.
- Display students above the class average.
- Rank students by percentage, with tied percentages sharing a rank.

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Run the project

Open a terminal in this project folder and set the admin password before launching.

### Windows PowerShell

```powershell
$env:STUDENT_ADMIN_PASSWORD = "choose-a-private-password"
python main.py
```

### Git Bash

```bash
export STUDENT_ADMIN_PASSWORD='choose-a-private-password'
python main.py
```

The program asks for the password without displaying the characters as you type.

The environment variable is temporary for that terminal session. Set it again in a new terminal session.

## CSV format

`storage.csv` uses one student per row:

```csv
Aarav,85,90,78
Mira,92,88,95
```

The file is created automatically when the first record is saved. Do not add a header row.

## Project structure

```text
student-management-system/
├── main.py
├── storage.py
├── student_records.py
├── reports.py
├── storage.csv       # created automatically; not committed
├── README.md
└── .gitignore
```

## Important notes

- Updating a record replaces that student's previous marks.
- Adding, updating, and deleting records immediately save the full current record set to CSV.
- Keep real student information private. Use fictional/sample data in a public repository.
- Never commit passwords or real student records to GitHub.
