import unittest

from split_bill import split_bill


class SplitBill(unittest.TestCase):
    def test_shares_add_up(self):
        for total, people in ((1000, 3), (1001, 3), (7, 4), (1, 4), (0, 2), (999, 1)):
            self.assertEqual(sum(split_bill(total, people)), total)

    def test_shares_are_fair(self):
        self.assertEqual(split_bill(1000, 3), [334, 333, 333])
        self.assertEqual(split_bill(11, 4), [3, 3, 3, 2])
        self.assertEqual(split_bill(12, 4), [3, 3, 3, 3])
        self.assertEqual(split_bill(1, 4), [1, 0, 0, 0])

    def test_bad_input_is_refused(self):
        for total, people in ((1000, 0), (1000, -1), (-1, 2)):
            with self.subTest(total=total, people=people), self.assertRaises(ValueError):
                split_bill(total, people)
        self.assertEqual(split_bill(0, 1), [0])


if __name__ == "__main__":
    unittest.main()
