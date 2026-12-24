"""Automated unit tests for student_app.py."""

import csv
import tempfile
import unittest
from pathlib import Path

from student_app import build_report, get_grade, get_status, load_students


class TestGradeAndStatus(unittest.TestCase):
    def test_normal_mark_returns_expected_grade_and_status(self):
        self.assertEqual(get_grade(85), "A")
        self.assertEqual(get_status(85), "PASS")

    def test_boundary_mark_of_50_is_a_pass(self):
        self.assertEqual(get_grade(50), "D")
        self.assertEqual(get_status(50), "PASS")

    def test_zero_mark_is_fail(self):
        self.assertEqual(get_grade(0), "F")
        self.assertEqual(get_status(0), "FAIL")

    def test_invalid_mark_is_rejected(self):
        with self.assertRaises(ValueError):
            get_grade(101)
        with self.assertRaises(ValueError):
            get_grade(-1)


class TestCsvLoadingAndReport(unittest.TestCase):
    def write_csv(self, rows, headers=None):
        temp_file = tempfile.NamedTemporaryFile(
            mode="w", newline="", encoding="utf-8", suffix=".csv", delete=False
        )
        self.addCleanup(Path(temp_file.name).unlink, missing_ok=True)
        fieldnames = headers or ["Student_ID", "Name", "Age", "Course", "Mark"]
        writer = csv.DictWriter(temp_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
        temp_file.close()
        return temp_file.name

    def test_loads_valid_student_record(self):
        csv_path = self.write_csv(
            [{
                "Student_ID": "201",
                "Name": "Amina",
                "Age": "20",
                "Course": "AI",
                "Mark": "75",
            }]
        )
        students = load_students(csv_path)
        self.assertEqual(len(students), 1)
        self.assertEqual(students[0]["name"], "Amina")
        self.assertEqual(students[0]["mark"], 75)

    def test_invalid_numeric_input_is_rejected(self):
        csv_path = self.write_csv(
            [{
                "Student_ID": "202",
                "Name": "Omar",
                "Age": "twenty",
                "Course": "Computing",
                "Mark": "70",
            }]
        )
        with self.assertRaises(ValueError):
            load_students(csv_path)

    def test_empty_student_list_does_not_divide_by_zero(self):
        report = build_report([])
        self.assertEqual(report["total_students"], 0)
        self.assertIsNone(report["average"])
        self.assertEqual(report["passed"], 0)
        self.assertEqual(report["failed"], 0)


if __name__ == "__main__":
    unittest.main()
