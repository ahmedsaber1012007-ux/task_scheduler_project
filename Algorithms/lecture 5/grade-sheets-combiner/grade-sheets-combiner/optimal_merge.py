import heapq
import sys
from functools import lru_cache


def _check(sizes):
    if any(s < 0 for s in sizes):
        raise ValueError("sizes must not be negative")


def optimal_merge_plan(sizes):
    _check(sizes)
    heap = list(sizes)
    heapq.heapify(heap)
    steps = []
    total = 0
    while len(heap) > 1:
        x = heapq.heappop(heap)
        y = heapq.heappop(heap)
        merged = x + y
        total += merged
        steps.append((x, y, merged))
        heapq.heappush(heap, merged)
    return total, steps


def optimal_merge_cost(sizes):
    return optimal_merge_plan(sizes)[0]


def sequential_cost(sizes):
    _check(sizes)
    total = 0
    running = 0
    for i, s in enumerate(sizes):
        running += s
        if i > 0:
            total += running
    return total


def left_to_right_cost(sizes):
    return sequential_cost(list(sizes))


def largest_first_cost(sizes):
    return sequential_cost(sorted(sizes, reverse=True))


def brute_force_cost(sizes):
    _check(sizes)

    @lru_cache(maxsize=None)
    def best(state):
        if len(state) <= 1:
            return 0
        result = None
        for i in range(len(state)):
            for j in range(i + 1, len(state)):
                merged = state[i] + state[j]
                rest = [state[k] for k in range(len(state)) if k != i and k != j]
                rest.append(merged)
                cost = merged + best(tuple(sorted(rest)))
                if result is None or cost < result:
                    result = cost
        return result

    return best(tuple(sorted(sizes)))


def format_plan(sizes):
    total, steps = optimal_merge_plan(sizes)
    lines = [f"sheet sizes: {list(sizes)}"]
    for n, (x, y, merged) in enumerate(steps, 1):
        lines.append(f"step {n}: merge {x} + {y} -> {merged} (cost {merged})")
    lines.append(f"total cost: {total}")
    lines.append(f"left to right: {left_to_right_cost(sizes)}")
    lines.append(f"largest first: {largest_first_cost(sizes)}")
    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("usage: python optimal_merge.py 4 6 9 2 3")
        sys.exit(1)
    print(format_plan([int(a) for a in sys.argv[1:]]))


if __name__ == "__main__":
    main()
