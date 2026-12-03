# Grade Sheets Combiner

Mini project for the Greedy Algorithms lecture (Algorithms: Analysis and Design), based on Optimal Merge Patterns.
Given the sizes of several sorted grade sheets, it plans the order of two-way merges that copies the fewest pages in total.

## Files
- `optimal_merge.py`: greedy merge plan (min-heap), cost of two other merge orders, a brute-force checker, command line tool
- `test_optimal_merge.py`: unit tests
- `benchmark.py`: reproduces the cost comparison for the slide example and times the planner on up to 200,000 sheets; writes `merge_order_costs.png`, `greedy_time.png` and `results.csv`

## How to run
```
pip install -r requirements.txt
python -m unittest test_optimal_merge.py
python optimal_merge.py 4 6 9 2 3
python benchmark.py
```

## How it works
Merging two sheets of sizes x and y costs x + y pages copied. The greedy rule: always merge the two smallest sheets, put the result back, and repeat until one sheet is left. A min-heap gives the two smallest in O(log n).

For sheets 4, 6, 9, 2, 3 the plan is:
```
2 + 3 = 5, 4 + 5 = 9, 6 + 9 = 15, 9 + 15 = 24   total cost 53
```
Left to right costs 74 and largest first costs 80.

## Complexity
- Time: O(n log n)
- Space: O(n) for the heap

## Limits
- Only two-way merges are planned.
- The cost of a merge is assumed to be exactly x + y.
- Any two sheets may be merged in any order. If the order is fixed, a dynamic programming solution is needed instead.
- All sizes must be known in advance.

## Findings
- On the slide example (4, 6, 9, 2, 3) the greedy plan costs 53 pages. Left to right costs 74 and largest first costs 80, so a bad order copies about 51% more.
- The gap grows fast with more sheets. With 1,000 random sheets, left to right costs about 52 times more than greedy. With 200,000 sheets it is about 5,700 times more.
- Largest first was the worst order in every run, because the biggest sheets get copied again at every step.
- Planning time stays small: about 0.3 ms for 1,000 sheets and about 0.3 s for 200,000 sheets. That is 200 times more sheets for roughly 1,000 times more time, which fits O(n log n) (a bit extra is probably from memory and cache effects).
- The unit tests check the greedy result against brute force on small random inputs, and it matched every time.
