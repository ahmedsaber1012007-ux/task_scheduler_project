"""
Sorting Benchmark Lab
Compare Insertion Sort, Merge Sort, Quick Sort, and Python sorted()
on sorted, reverse-sorted, and random input.

Run:
    python main.py
Optional:
    python main.py --max-insertion-n 10000

Insertion Sort is quadratic on reverse/random inputs, so its benchmark is
capped by default to avoid extremely long runs. Other algorithms run through
n=100,000. Skipped runs are explicitly recorded as "SKIPPED_LIMIT".
"""

import argparse
import csv
import random
import time
from pathlib import Path

SIZES = [1_000, 5_000, 10_000, 25_000, 50_000, 100_000]
INPUT_TYPES = ["Sorted", "Reverse-sorted", "Random"]
ALGORITHMS = ["Insertion Sort", "Merge Sort", "Quick Sort", "Python sorted()"]
ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "results"
CHARTS_DIR = ROOT / "charts"


def insertion_sort(values):
    arr = values.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(values):
    if len(values) <= 1:
        return values.copy()
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(values):
    """Iterative quicksort with median-of-three pivot and 3-way partition."""
    arr = values.copy()
    if len(arr) < 2:
        return arr

    stack = [(0, len(arr) - 1)]
    while stack:
        lo, hi = stack.pop()
        while lo < hi:
            mid = (lo + hi) // 2
            candidates = [arr[lo], arr[mid], arr[hi]]
            candidates.sort()
            pivot = candidates[1]

            # Dutch-national-flag partition: < pivot | == pivot | > pivot
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1

            # Continue with the smaller partition and stack the larger one
            # to limit stack growth.
            left_size = lt - lo
            right_size = hi - gt
            if left_size < right_size:
                if gt + 1 < hi:
                    stack.append((gt + 1, hi))
                hi = lt - 1
            else:
                if lo < lt - 1:
                    stack.append((lo, lt - 1))
                lo = gt + 1
    return arr


def build_input(n, input_type, seed):
    if input_type == "Sorted":
        return list(range(n))
    if input_type == "Reverse-sorted":
        return list(range(n, 0, -1))
    values = list(range(n))
    random.Random(seed).shuffle(values)
    return values


def benchmark_one(func, data):
    start = time.perf_counter()
    result = func(data)
    elapsed_ms = (time.perf_counter() - start) * 1000
    if result != sorted(data):
        raise AssertionError(f"{func.__name__} returned an incorrect result")
    return elapsed_ms


def main():
    parser = argparse.ArgumentParser(description="Run sorting algorithm benchmarks.")
    parser.add_argument(
        "--max-insertion-n", type=int, default=10_000,
        help="Largest input size for Insertion Sort (default: 10000)."
    )
    args = parser.parse_args()

    RESULTS_DIR.mkdir(exist_ok=True)
    CHARTS_DIR.mkdir(exist_ok=True)

    functions = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Python sorted()": sorted,
    }
    rows = []

    for input_type in INPUT_TYPES:
        for n in SIZES:
            data = build_input(n, input_type, seed=2026 + n)
            for algorithm in ALGORITHMS:
                if algorithm == "Insertion Sort" and n > args.max_insertion_n:
                    rows.append({
                        "input_type": input_type,
                        "n": n,
                        "algorithm": algorithm,
                        "time_ms": "",
                        "status": "SKIPPED_LIMIT",
                    })
                    print(f"{input_type:16} n={n:6} | {algorithm:16} | skipped (limit)")
                    continue

                elapsed = benchmark_one(functions[algorithm], data)
                rows.append({
                    "input_type": input_type,
                    "n": n,
                    "algorithm": algorithm,
                    "time_ms": round(elapsed, 4),
                    "status": "OK",
                })
                print(
                    f"{input_type:16} n={n:6} | {algorithm:16} | "
                    f"{elapsed:10.4f} ms"
                )

    csv_path = RESULTS_DIR / "benchmark_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["input_type", "n", "algorithm", "time_ms", "status"]
        )
        writer.writeheader()
        writer.writerows(rows)

    # One chart for each input type, plus a chart comparing input patterns.
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nInstall matplotlib to create charts: python -m pip install matplotlib")
        print(f"CSV saved to {csv_path}")
        return

    for input_type in INPUT_TYPES:
        plt.figure(figsize=(9, 5.5))
        for algorithm in ALGORITHMS:
            selected = [
                r for r in rows
                if r["input_type"] == input_type
                and r["algorithm"] == algorithm
                and r["status"] == "OK"
            ]
            if selected:
                plt.plot(
                    [int(r["n"]) for r in selected],
                    [float(r["time_ms"]) for r in selected],
                    marker="o",
                    label=algorithm,
                )
        plt.xlabel("Input size (n)")
        plt.ylabel("Runtime (milliseconds)")
        plt.title(f"Sorting Benchmark - {input_type} Input")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(CHARTS_DIR / f"{input_type.lower().replace('-', '_')}.png", dpi=160)
        plt.close()

    # Summary chart at n <= insertion cap, showing algorithm comparisons by pattern.
    plt.figure(figsize=(9, 5.5))
    for input_type in INPUT_TYPES:
        selected = [
            r for r in rows
            if r["input_type"] == input_type
            and r["algorithm"] == "Python sorted()"
            and r["status"] == "OK"
        ]
        plt.plot(
            [int(r["n"]) for r in selected],
            [float(r["time_ms"]) for r in selected],
            marker="o",
            label=f"Python sorted() - {input_type}",
        )
    plt.xlabel("Input size (n)")
    plt.ylabel("Runtime (milliseconds)")
    plt.title("Built-in Python Sorting Across Input Types")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "python_sorted_input_comparison.png", dpi=160)
    plt.close()

    print(f"\nResults saved to: {csv_path}")
    print(f"Charts saved to: {CHARTS_DIR}")


if __name__ == "__main__":
    main()
