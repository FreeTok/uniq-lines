import unittest

from uniq import unique


class UniqueTests(unittest.TestCase):
    def test_order(self):
        self.assertEqual(list(unique(["b", "a", "b"])), ["b", "a"])

    def test_case_sensitive(self):
        self.assertEqual(list(unique(["A", "a"])), ["A", "a"])

    def test_ignore_case(self):
        self.assertEqual(list(unique(["Red", "RED"], ignore_case=True)), ["Red"])

    def test_blank_lines(self):
        self.assertEqual(list(unique(["", "a", ""])), ["", "a"])
