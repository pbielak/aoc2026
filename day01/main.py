"""Day 01"""
from collections import Counter
from functools import reduce
from operator import mul


def solve(path: str) -> tuple[int, int]:
    with open(path, "r") as fin:
        ids = [int(line) for line in fin.read().strip().split("\n")]

    n = 3
    top_ids, _ = zip(*Counter(ids).most_common())

    p1 = reduce(mul, top_ids[:n])
    p2 = reduce(mul, top_ids[-n:])
    return p1, p2


def main() -> None:
    assert solve("data/example.txt") == (186_276, 193_050)

    p1, p2 = solve("data/input.txt")
    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()