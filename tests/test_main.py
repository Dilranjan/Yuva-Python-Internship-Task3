import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

# Allows importing the application without installing MySQL connector.
# Actual database calls are mocked in these unit tests.
try:
    import mysql.connector  # noqa: F401
except ImportError:
    mysql_module = types.ModuleType("mysql")
    connector_module = types.ModuleType("mysql.connector")
    class FakeError(Exception):
        pass
    connector_module.Error = FakeError
    connector_module.connect = lambda **kwargs: None
    mysql_module.connector = connector_module
    sys.modules["mysql"] = mysql_module
    sys.modules["mysql.connector"] = connector_module

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import main


class InputValidationTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["abc", "0", "3"])
    def test_read_int_retries_invalid_and_below_minimum(self, mocked_input):
        self.assertEqual(main.read_int("Number: ", minimum=1), 3)
        self.assertEqual(mocked_input.call_count, 3)

    @patch("builtins.input", side_effect=["   ", "Aman"])
    def test_read_text_rejects_empty_value(self, mocked_input):
        self.assertEqual(main.read_text("Name: "), "Aman")
        self.assertEqual(mocked_input.call_count, 2)


class StudentTests(unittest.TestCase):
    @patch("builtins.input", side_effect=[
        "STU101", "Aman Kumar", "aman@example.com", "9876543210", "BCA", "2"
    ])
    @patch.object(main, "run_query", return_value=1)
    def test_add_student_uses_parameterized_insert(self, mocked_query, mocked_input):
        main.add_student()
        sql, values = mocked_query.call_args.args
        self.assertIn("INSERT INTO students", sql)
        self.assertEqual(values, (
            "STU101", "Aman Kumar", "aman@example.com", "9876543210", "BCA", 2
        ))

    @patch("builtins.input", return_value="UNKNOWN")
    @patch.object(main, "run_query", return_value=[])
    def test_search_unknown_student_does_not_crash(self, mocked_query, mocked_input):
        main.search_student()
        mocked_query.assert_called_once()


class AttendanceTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["STU101", "2026-12-10", "present"])
    @patch.object(main, "run_query", side_effect=[[{"student_id": "STU101"}], 1])
    def test_valid_attendance_is_saved_with_normalized_status(
        self, mocked_query, mocked_input
    ):
        main.mark_attendance()
        self.assertEqual(mocked_query.call_count, 2)
        self.assertEqual(
            mocked_query.call_args.args[1], ("STU101", "2026-12-10", "Present")
        )

    @patch("builtins.input", side_effect=["STU101", "10-12-2026"])
    @patch.object(main, "run_query", return_value=[{"student_id": "STU101"}])
    def test_invalid_attendance_date_is_not_inserted(self, mocked_query, mocked_input):
        main.mark_attendance()
        self.assertEqual(mocked_query.call_count, 1)


class MarksAndFeesTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["STU101", "Python", "Internal", "101", "100"])
    @patch.object(main, "run_query", side_effect=[[{"student_id": "STU101"}], 1])
    def test_marks_above_100_are_rejected_and_reprompted(
        self, mocked_query, mocked_input
    ):
        main.add_marks()
        self.assertEqual(mocked_query.call_count, 2)
        self.assertEqual(
            mocked_query.call_args.args[1], ("STU101", "Python", "Internal", 100)
        )

    @patch("builtins.input", return_value="UNKNOWN")
    @patch.object(main, "run_query", return_value=[])
    def test_fee_payment_stops_for_unknown_student(self, mocked_query, mocked_input):
        main.record_fee()
        mocked_query.assert_called_once()


if __name__ == "__main__":
    unittest.main(verbosity=2)
