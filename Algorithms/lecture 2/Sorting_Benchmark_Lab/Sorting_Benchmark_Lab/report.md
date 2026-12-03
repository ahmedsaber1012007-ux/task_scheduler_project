# Sorting Benchmark Lab: Empirical Comparison of Sorting Algorithms

## Objective
This project compares Insertion Sort, Merge Sort, Quick Sort, and Python's built-in `sorted()` on sorted, reverse-sorted, and random integer lists. The tested sizes are 1,000, 5,000, 10,000, 25,000, 50,000, and 100,000.

## Methodology
The algorithms were implemented in Python (except `sorted()`, which is Python's built-in sorting function). Runtime was measured with `time.perf_counter()`. Each result was checked against Python's `sorted()` output to verify correctness. Random lists were generated with a fixed seed so runs are reproducible. Results are stored in `results/benchmark_results.csv`, and charts are saved in `charts/`.

## Practical limitation
Insertion Sort has O(n²) average- and worst-case time complexity. At 100,000 elements, a reverse/random case can require billions of comparisons and take an impractically long time. To keep the experiment usable, the supplied script measures Insertion Sort through n=10,000 by default and records larger tests as `SKIPPED_LIMIT`. Merge Sort, Quick Sort, and Python `sorted()` are measured at all listed sizes. This limit is explicit and is not presented as a measured runtime.

## Complexity analysis
| Algorithm | Best case | Average case | Worst case |
|---|---:|---:|---:|
| Insertion Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) |
| Python `sorted()` (Timsort) | O(n) on already ordered runs | O(n log n) | O(n log n) |

## Discussion and conclusion
Insertion Sort is simple and can be fast on small or already sorted inputs, but its quadratic growth makes it unsuitable for large random or reverse-sorted inputs. Merge Sort provides O(n log n) behavior across input patterns. Quick Sort is generally efficient, though its theoretical worst case is quadratic; the implementation uses a median-of-three pivot and three-way partitioning to reduce common problems. Python's built-in `sorted()` is highly optimized and is expected to perform strongly in practical tests. Actual timings vary with the computer, Python version, and background processes; use the included CSV and charts from a fresh run for the final report.
