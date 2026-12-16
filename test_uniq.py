import unittest

from uniq import counted, unique


class UniqueTests(unittest.TestCase):
    def test_order(self):
        self.assertEqual(list(unique(["b", "a", "b"])), ["b", "a"])

    def test_case_sensitive(self):
        self.assertEqual(list(unique(["A", "a"])), ["A", "a"])

    def test_ignore_case(self):
        self.assertEqual(list(unique(["Red", "RED"], ignore_case=True)), ["Red"])

    def test_blank_lines(self):
        self.assertEqual(list(unique(["", "a", ""])), ["", "a"])

    def test_count(self):
        self.assertEqual(list(counted(["b", "a", "b"])), ["2 b", "1 a"])

    def test_count_ignore_case(self):
        self.assertEqual(list(counted(["Red", "red"], ignore_case=True)), ["2 Red"])
