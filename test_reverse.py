import unittest
from reverse import reverse_string


class TestReverseString(unittest.TestCase):

    # -------- Normal Cases --------
    def test_regular_string(self):
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_with_spaces(self):
        self.assertEqual(reverse_string("hello world"), "dlrow olleh")

    def test_with_numbers(self):
        self.assertEqual(reverse_string("abc123"), "321cba")

    # -------- Edge Cases --------
    def test_empty_string(self):
        self.assertEqual(reverse_string(""), "")

    def test_single_character(self):
        self.assertEqual(reverse_string("a"), "a")

    def test_none_input(self):
        with self.assertRaises(ValueError):
            reverse_string(None)


if __name__ == "__main__":
    unittest.main()