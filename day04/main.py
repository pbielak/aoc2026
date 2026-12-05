"""Day 04"""
from typing import Generator


COLORS = ["r", "o", "y", "g", "b", "v"]


def read_data(path: str) -> list[str]:
    with open(path, "r") as fin:
        return fin.read().strip().split("\n")


def solve_part_1(barcodes: list[str]) -> int:
    ans = 0

    for barcode in barcodes:
        ans += find_pattern_size(barcode)

    return ans


def to_windows(barcode: str, n: int) -> Generator[str]:
    for idx in range(0, len(barcode), n):
        yield barcode[idx:idx+n]


def maybe_update_instructions(inst: list[str], window: str) -> tuple[bool, list[str]]:
    out_inst = inst[:]
    for idx in range(len(window)):
        i, w = out_inst[idx], window[idx]

        # i, w
        # x, x => OK
        # ?, ? => OK
        # ?, x => OK + override i
        # x, ? => OK
        # x, y => ERR

        if i != w:
            if i == "?" and w in COLORS:
                out_inst[idx] = w
            elif i in COLORS and w == "?":
                continue
            else:
                return False, []

    return True, out_inst


def find_pattern_size(barcode: str) -> int:
    size = 1
    while True:
        if size > len(barcode):
            raise RuntimeError("Should not happen")
        
        inst = ["?"] * size
        all_windows_matched = True

        for w in to_windows(barcode, size):
            m, inst = maybe_update_instructions(inst, w)
            if not m:
                all_windows_matched = False
                break

        if all_windows_matched:
            break
        
        size += 1

    return size



def solve_part_2(barcodes: list[str]) -> int:
    barcode = "".join(barcodes)
    return find_pattern_size(barcode)


def tests() -> None:
    assert solve_part_1(read_data("data/example.txt")) == 16
    assert solve_part_2(read_data("data/example2.txt")) == 16


def main() -> None:
    tests()

    data = read_data("data/input.txt")

    p1 = solve_part_1(data)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(data)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()