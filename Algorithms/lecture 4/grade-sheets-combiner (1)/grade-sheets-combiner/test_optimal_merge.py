import random
import unittest

from optimal_merge import (optimal_merge_plan, optimal_merge_cost,
                           left_to_right_cost, largest_first_cost,
                           brute_force_cost)

SHEETS = [4, 6, 9, 2, 3]


class TestOptimalMerge(unittest.TestCase):
    def test_slide_example_costs(self):
        self.assertEqual(optimal_merge_cost(SHEETS), 53)
        self.assertEqual(left_to_right_cost(SHEETS), 74)
        self.assertEqual(largest_first_cost(SHEETS), 80)

    def test_slide_example_steps(self):
        total, steps = optimal_merge_plan(SHEETS)
        self.assertEqual(steps, [(2, 3, 5), (4, 5, 9), (6, 9, 15), (9, 15, 24)])
        self.assertEqual(total, sum(m for _, _, m in steps))

    def test_poor_order_costs_51_percent_more(self):
        self.assertAlmostEqual(80 / 53, 1.509, places=2)

    def test_empty_and_single(self):
        self.assertEqual(optimal_merge_plan([]), (0, []))
        self.assertEqual(optimal_merge_plan([7]), (0, []))

    def test_two_sheets(self):
        self.assertEqual(optimal_merge_cost([3, 5]), 8)

    def test_equal_sizes(self):
        self.assertEqual(optimal_merge_cost([2, 2, 2, 2]), 16)

    def test_negative_size_rejected(self):
        with self.assertRaises(ValueError):
            optimal_merge_cost([3, -1])

    def test_input_not_modified(self):
        data = [4, 6, 9, 2, 3]
        optimal_merge_plan(data)
        left_to_right_cost(data)
        largest_first_cost(data)
        self.assertEqual(data, [4, 6, 9, 2, 3])

    def test_greedy_matches_brute_force(self):
        random.seed(2)
        for _ in range(60):
            sizes = [random.randint(1, 30) for _ in range(random.randint(1, 7))]
            self.assertEqual(optimal_merge_cost(sizes), brute_force_cost(sizes))

    def test_greedy_never_worse_than_other_orders(self):
        random.seed(4)
        for _ in range(200):
            sizes = [random.randint(1, 100) for _ in range(random.randint(1, 40))]
            best = optimal_merge_cost(sizes)
            self.assertLessEqual(best, left_to_right_cost(sizes))
            self.assertLessEqual(best, largest_first_cost(sizes))


if __name__ == "__main__":
    unittest.main()
