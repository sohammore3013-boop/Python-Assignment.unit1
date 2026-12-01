"""Automated version of the 12 test cases in the Testing Report, plus extra checks.

Run from the project folder:  python3 tests/test_library_system.py
"""
import contextlib
import io
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import library_system as ls


def run(func, *inputs):
    """Call func() with scripted input() answers; return everything it printed."""
    out = io.StringIO()
    with mock.patch("builtins.input", side_effect=list(inputs)), contextlib.redirect_stdout(out):
        func()
    return out.getvalue()


def find(book_id):
    return next((b for b in ls.library if b["book_id"] == book_id), None)


class LibraryTestCase(unittest.TestCase):
    def setUp(self):
        ls.library.clear()

    def add_python_book(self, copies="3"):
        return run(ls.add_book, "B101", "Python Programming", "R. Nair", copies)


class TestDocumentedCases(LibraryTestCase):
    def test_01_add_new_book(self):
        out = self.add_python_book()
        self.assertIn("added successfully", out)
        self.assertEqual(find("B101")["available_copies"], 3)
        self.assertEqual(find("B101")["total_copies"], 3)

    def test_02_duplicate_id_rejected(self):
        self.add_python_book()
        out = run(ls.add_book, "B101")
        self.assertIn("already exists", out)
        self.assertEqual(len(ls.library), 1)

    def test_03_non_numeric_copies(self):
        out = run(ls.add_book, "B101", "T", "A", "abc")
        self.assertIn("valid whole number", out)
        self.assertEqual(ls.library, [])

    def test_03b_zero_negative_and_decimal_copies(self):
        for bad, message in (("0", "positive"), ("-2", "positive"), ("2.5", "valid whole number")):
            out = run(ls.add_book, "B9", "T", "A", bad)
            self.assertIn(message, out, bad)
        self.assertEqual(ls.library, [])

    def test_04_display_table(self):
        self.add_python_book()
        out = run(ls.display_books)
        for part in ("ID", "Title", "Author", "Total", "Available", "B101", "Python Programming", "R. Nair"):
            self.assertIn(part, out)

    def test_04b_display_empty(self):
        self.assertIn("No books available", run(ls.display_books))

    def test_05_search_existing_by_title_and_id(self):
        self.add_python_book()
        self.assertIn("B101", run(ls.search_book, "Python"))
        self.assertIn("B101", run(ls.search_book, "python"))   # case-insensitive
        self.assertIn("B101", run(ls.search_book, "b101"))     # by ID

    def test_06_search_missing(self):
        self.add_python_book()
        self.assertIn("No matching book found", run(ls.search_book, "Chemistry"))

    def test_07_issue_available(self):
        self.add_python_book()
        out = run(ls.issue_book, "B101")
        self.assertIn("issued successfully", out)
        self.assertEqual(find("B101")["available_copies"], 2)

    def test_08_issue_out_of_stock(self):
        self.add_python_book("1")
        run(ls.issue_book, "B101")
        out = run(ls.issue_book, "B101")
        self.assertIn("out of stock", out)
        self.assertEqual(find("B101")["available_copies"], 0)

    def test_08b_issue_unknown_id(self):
        self.assertIn("Book ID not found", run(ls.issue_book, "NOPE"))

    def test_09_return_book(self):
        self.add_python_book()
        run(ls.issue_book, "B101")
        out = run(ls.return_book, "B101")
        self.assertIn("returned successfully", out)
        self.assertEqual(find("B101")["available_copies"], 3)

    def test_10_return_when_all_present(self):
        run(ls.add_book, "B102", "Data Structures", "S. Rao", "2")
        out = run(ls.return_book, "B102")
        self.assertIn("already in the library", out)
        self.assertEqual(find("B102")["available_copies"], 2)

    def test_10b_return_unknown_id(self):
        self.assertIn("Book ID not found", run(ls.return_book, "NOPE"))

    def test_11_invalid_menu_choice(self):
        out = run(ls.main, "9", "abc", "", "6")
        self.assertEqual(out.count("Invalid choice"), 3)
        self.assertIn("Goodbye", out)

    def test_12_exit(self):
        out = run(ls.main, "6")
        self.assertIn("Goodbye", out)


class TestAccuracyRequirement(LibraryTestCase):
    """Non-functional requirement: available copies must always be correct."""

    def test_available_never_outside_zero_to_total(self):
        self.add_python_book("2")
        for _ in range(5):
            run(ls.issue_book, "B101")
            self.assertTrue(0 <= find("B101")["available_copies"] <= 2)
        for _ in range(5):
            run(ls.return_book, "B101")
            self.assertTrue(0 <= find("B101")["available_copies"] <= 2)
        self.assertEqual(find("B101")["available_copies"], 2)

    def test_full_workflow_through_menu(self):
        out = run(ls.main, "1", "B1", "Algorithms", "T. Cormen", "2",
                  "4", "B1", "4", "B1", "4", "B1", "5", "B1", "2", "6")
        self.assertIn("out of stock", out)
        self.assertEqual(find("B1")["available_copies"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
