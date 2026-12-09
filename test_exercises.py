"""Tests for the 10 representative sample exercises.

The tutor site grades by comparing a learner program's stdout with the
expected output, so these tests capture stdout the same way.

Run with either:
    python3 -m unittest test_exercises -v
    python3 -m pytest test_exercises.py -v
"""

import io
import unittest
from contextlib import redirect_stdout

import exercises_extra
import sample_exercises


def run_and_capture(func):
    """Run func() and return its stdout with the trailing newline stripped."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        func()
    return buf.getvalue().strip()


class TestOriginalFive(unittest.TestCase):
    """Exercises from sample_exercises.py (chapters 1-5)."""

    def test_1_1_gib_conversion(self):
        self.assertEqual(run_and_capture(sample_exercises.exercise_1_1), "476.84")

    def test_2_3_list_slicing(self):
        self.assertEqual(run_and_capture(sample_exercises.exercise_2_3), "[20, 30, 40]")

    def test_3_2_shallow_copy_trap(self):
        self.assertEqual(
            run_and_capture(sample_exercises.exercise_3_2),
            "[[1, 0, 0], [0, 0, 0], [0, 0, 0]]",
        )

    def test_4_1_count_divisible(self):
        self.assertEqual(run_and_capture(sample_exercises.exercise_4_1), "47")

    def test_5_2_recursion(self):
        self.assertEqual(run_and_capture(sample_exercises.exercise_5_2), "14")


class TestExtraFive(unittest.TestCase):
    """Exercises from exercises_extra.py (chapters 6-7 style)."""

    def test_6_1_reverse_string(self):
        self.assertEqual(run_and_capture(exercises_extra.exercise_6_1), "nohtyP")

    def test_6_3_word_frequency(self):
        self.assertEqual(run_and_capture(exercises_extra.exercise_6_3), "3")

    def test_7_1_sum_of_squares(self):
        self.assertEqual(run_and_capture(exercises_extra.exercise_7_1), "385")

    def test_7_2_caesar_shift(self):
        self.assertEqual(run_and_capture(exercises_extra.exercise_7_2), "DEF123&*ABC")

    def test_7_4_sort_by_score(self):
        self.assertEqual(run_and_capture(exercises_extra.exercise_7_4), "Bob")


if __name__ == "__main__":
    unittest.main()
