# Student Performance Report

## Purpose
This Python application reads student records from a CSV file, validates the records, assigns a grade and pass/fail status, and displays a summary including the average mark and the number of students who passed or failed.

## Requirements
- Python 3.10 or later
- No third-party packages are required for the application or tests
- A CSV file with the columns: `Student_ID`, `Name`, `Age`, `Course`, `Mark`

## Project files
```text
LO5_Student_Performance_Project/
├── student_app.py
├── student_data.csv
├── test_student_app.py
├── tests/
│   └── test_student_app.py
├── .github/
│   └── workflows/
│       └── tests.yml
└── README.md
```

## Setup
1. Install Python 3.10 or later.
2. Open this project folder in Visual Studio Code or a terminal.
3. Keep `student_data.csv` in the project folder, or provide a path to another CSV file.

## Run the application
```bash
python student_app.py
```
To provide a different CSV file:
```bash
python student_app.py path/to/student_data.csv
```

## Run the automated tests
From the project root:
```bash
python -m unittest discover -s tests -v
```

## Validation and error handling
The application checks that the required columns exist, numeric values can be converted, age is positive, marks are between 0 and 100, and names/courses are not blank. It handles missing files and invalid CSV data with a readable error message instead of an unhandled traceback. An empty dataset produces a zero-student summary without dividing by zero.

## Grade boundaries
- A: 80–100
- B: 70–79
- C: 60–69
- D: 50–59
- F: 0–49

A mark of 50 or above is a PASS.

## Continuous integration
A GitHub Actions workflow in `.github/workflows/tests.yml` runs the unit tests when code is pushed to the repository or a pull request is opened. The workflow result is visible in the repository's **Actions** tab.
