import csv
import random
import time

import matplotlib.pyplot as plt

from optimal_merge import (optimal_merge_cost, left_to_right_cost,
                           largest_first_cost)

SHEETS = [4, 6, 9, 2, 3]
SIZES = [1_000, 5_000, 10_000, 50_000, 100_000, 200_000]
REPEATS = 3


def best_time(func, data):
    best = float("inf")
    for _ in range(REPEATS):
        start = time.perf_counter()
        func(data)
        best = min(best, time.perf_counter() - start)
    return best


def main():
    example = [
        ("Greedy: smallest two", optimal_merge_cost(SHEETS)),
        ("Left to right", left_to_right_cost(SHEETS)),
        ("Largest first", largest_first_cost(SHEETS)),
    ]
    plt.figure(figsize=(6, 4))
    bars = plt.bar([e[0] for e in example], [e[1] for e in example],
                   color=["#2ca25f", "#e6962d", "#d6455d"])
    for bar, (_, cost) in zip(bars, example):
        plt.text(bar.get_x() + bar.get_width() / 2, cost + 1, str(cost), ha="center")
    plt.title("Total merge cost for sheets 4, 6, 9, 2, 3")
    plt.ylabel("pages copied")
    plt.tight_layout()
    plt.savefig("merge_order_costs.png", dpi=150)

    rows = []
    for n in SIZES:
        random.seed(n)
        sizes = [random.randint(1, 1000) for _ in range(n)]
        greedy = optimal_merge_cost(sizes)
        ltr = left_to_right_cost(sizes)
        lf = largest_first_cost(sizes)
        t = best_time(optimal_merge_cost, sizes)
        rows.append((n, greedy, ltr, lf, t))
        print(f"n={n:7} greedy={greedy:12} left_to_right={ltr:15} "
              f"largest_first={lf:15} time={t:.4f}s")

    with open("results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sheets", "greedy_cost", "left_to_right_cost",
                    "largest_first_cost", "greedy_seconds"])
        w.writerows(rows)

    plt.figure(figsize=(6, 4))
    plt.plot([r[0] for r in rows], [r[4] for r in rows], "o-")
    plt.title("Greedy merge planning time (heap, O(n log n))")
    plt.xlabel("number of sheets")
    plt.ylabel("time (s)")
    plt.tight_layout()
    plt.savefig("greedy_time.png", dpi=150)


if __name__ == "__main__":
    main()
