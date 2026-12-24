
"""Student Performance Report application.

Reads student records from a CSV file, validates the data,
assigns grades, and displays a summary of student performance.
"""

import argparse
import csv
import sys
from pathlib import Path


REQUIRED_COLUMNS = {"Student_ID", "Name", "Age", "Course", "Mark"}


def get_grade(mark):
    """Return the grade for a mark between 0 and 100."""
    if not isinstance(mark, int) or isinstance(mark, bool):
        raise ValueError("Mark must be an integer.")

    if not 0 <= mark <= 100:
        raise ValueError("Mark must be between 0 and 100.")

    if mark >= 80:
        return "A"
    if mark >= 70:
        return "B"
    if mark >= 60:
        return "C"
    if mark >= 50:
        return "D"
    return "F"


def get_status(mark):
    """Return PASS for marks of 50 or above; otherwise FAIL."""
    get_grade(mark)
    return "PASS" if mark >= 50 else "FAIL"


def load_students(csv_path):
    """Load and validate student records from a CSV file."""
    students = []
    path = Path(csv_path)

    with path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        if reader.fieldnames is None:
            raise ValueError("The CSV file is empty or has no header row.")

        missing_columns = REQUIRED_COLUMNS - set(reader.fieldnames)

        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(
                f"CSV is missing required column(s): {missing}"
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                student_id = int(row["Student_ID"])
                name = row["Name"].strip()
                age = int(row["Age"])
                course = row["Course"].strip()
                mark = int(row["Mark"])
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"Invalid value on CSV row {row_number}."
                ) from error

            if not name or not course:
                raise ValueError(
                    f"Name and Course cannot be blank "
                    f"(CSV row {row_number})."
                )

            if age <= 0:
                raise ValueError(
                    f"Age must be a positive integer "
                    f"(CSV row {row_number})."
                )

            if not 0 <= mark <= 100:
                raise ValueError(
                    f"Mark must be between 0 and 100 "
                    f"(CSV row {row_number})."
                )

            students.append({
                "student_id": student_id,
                "name": name,
                "age": age,
                "course": course,
                "mark": mark,
            })

    return students


def build_report(students):
    """Create report rows and summary values."""
    if not students:
        return {
            "rows": [],
            "average": None,
            "total_students": 0,
            "passed": 0,
            "failed": 0,
        }

    rows = []

    for student in students:
        mark = student["mark"]

        rows.append({
            **student,
            "grade": get_grade(mark),
            "status": get_status(mark),
        })

    total_students = len(rows)
    passed = sum(row["status"] == "PASS" for row in rows)
    failed = total_students - passed
    average = round(
        sum(row["mark"] for row in rows) / total_students, 2
    )

    return {
        "rows": rows,
        "average": average,
        "total_students": total_students,
        "passed": passed,
        "failed": failed,
    }


def print_report(report):
    """Print a formatted student performance report."""
    print("STUDENT PERFORMANCE REPORT")
    print("-" * 72)

    if not report["rows"]:
        print("No student records were found.")
    else:
        print(
            f"{'ID':<8}{'Name':<12}{'Age':<6}{'Course':<16}"
            f"{'Mark':<8}{'Grade':<8}{'Status'}"
        )

        for row in report["rows"]:
            print(
                f"{row['student_id']:<8}{row['name']:<12}"
                f"{row['age']:<6}{row['course']:<16}"
                f"{row['mark']:<8}{row['grade']:<8}"
                f"{row['status']}"
            )

    print("-" * 72)
    print(f"Average Mark: {report['average']}")
    print(f"Total Students: {report['total_students']}")
    print(f"Passed: {report['passed']}")
    print(f"Failed: {report['failed']}")


def main():
    """Run the application and handle expected errors."""
    parser = argparse.ArgumentParser(
        description="Generate a student performance report."
    )

    parser.add_argument(
        "csv_file",
        nargs="?",
        default="student_data.csv",
        help="Path to the student CSV file.",
    )

    args = parser.parse_args()

    try:
        students = load_students(args.csv_file)
        report = build_report(students)
        print_report(report)

    except FileNotFoundError:
        print(
            f"Error: CSV file not found: {args.csv_file}",
            file=sys.stderr,
        )
        return 1

    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
