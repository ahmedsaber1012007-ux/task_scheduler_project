# Sorting Benchmark Lab

## Objective
Compare four sorting methods on sorted, reverse-sorted, and random data:
- Insertion Sort
- Merge Sort
- Quick Sort (median-of-three pivot, 3-way partition)
- Python's built-in `sorted()`

Input sizes: 1,000; 5,000; 10,000; 25,000; 50,000; 100,000.

## Requirements
- Python 3.9+
- matplotlib

Install matplotlib:
```bash
python -m pip install matplotlib
```

Run:
```bash
python main.py
```

## Important benchmark note
Insertion Sort has O(n^2) average and worst-case time. A reverse/random array of 100,000 items may require billions of comparisons and take a very long time. For that reason, the default script benchmarks Insertion Sort only up to n=10,000 and marks larger runs as `SKIPPED_LIMIT`. The other three algorithms run at all listed sizes. This is an intentional practical limit, not a failed experiment. You can change the cap:
```bash
python main.py --max-insertion-n 5000
```

## Outputs
- `results/benchmark_results.csv`: every test, runtime, and status.
- `charts/`: runtime charts.
- `report.md`: concise academic report.
- `results/sample_results.txt`: selected example measurements from the run used to prepare this package.

Measured times depend on computer hardware, Python version, and system load. Re-run `main.py` on the computer used for the final submission to refresh the results and charts.
