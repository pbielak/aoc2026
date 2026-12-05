"""Day 04"""
from itertools import product
from typing import Generator


COLORS = ["r", "o", "y", "g", "b", "v"]


def read_data(path: str) -> list[str]:
    with open(path, "r") as fin:
        return fin.read().strip().split("\n")


def matches(inst: str, barcode: str) -> bool:
    for idx, b in enumerate(barcode):
        if b == "?":
            continue

        if b != inst[idx % len(inst)]:
            return False

    return True


def generate_instructions(n: int) -> Generator[str]:
    for i in range(1, n + 1):
        for inst in product(COLORS, repeat=i):
            yield inst


def solve_part_1(barcodes: list[str]) -> int:
    ans = 0

    for barcode in barcodes:
        for inst in generate_instructions(len(barcode)):
            if matches(inst, barcode):
                ans += len(inst)
                break

    return ans


def solve_part_2(barcodes: list[str]) -> int:
    pass


def tests() -> None:
    # "matches" tests
    assert matches("rgb", "rgbrgbrgbr")
    assert matches("vr", "?rv")
    assert matches("ovyvo", "o??v???y")
    assert matches("bvbg", "??bg?v??")
    assert matches("b", "??b?????")

    # part tests
    assert solve_part_1(read_data("data/example.txt")) == 16


def main() -> None:
    tests()

    data = read_data("data/input.txt")

    p1 = solve_part_1(data)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(data)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()