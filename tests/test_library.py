import unittest
from src.library import Library, LibraryError


class TestLibrary(unittest.TestCase):


    def setUp(self):
        self.lib = Library()
        self.lib.add_book("B1", "1984", "George Orwell")


    # Sprint 1 Tests
    def test_add_book_success(self):
        self.lib.add_book("B2", "Dune", "Frank Herbert")
        self.assertIn("B2", self.lib.books)


    def test_add_book_duplicate(self):
        with self.assertRaises(LibraryError):
            self.lib.add_book("B1", "Duplicate", "Author")


    # Sprint 2 Tests
    def test_borrow_book(self):
        self.lib.borrow_book("B1")
        self.assertEqual(self.lib.books["B1"]["status"], "Borrowed")


    def test_borrow_unavailable(self):
        self.lib.borrow_book("B1")
        with self.assertRaises(LibraryError):
            self.lib.borrow_book("B1")


    def test_return_book(self):
        self.lib.borrow_book("B1")
        self.lib.return_book("B1")
        self.assertEqual(self.lib.books["B1"]["status"], "Available")


    # Sprint 3 Tests
    def test_report_content(self):
        report = self.lib.generate_report()
        self.assertIn("BookID | Title | Author | Status", report)
        self.assertIn("B1", report)


if __name__ == '__main__':
    unittest.main()