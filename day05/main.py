"""Day 05"""
from itertools import product


def read_data(path: str) -> list[str]:
    with open(path, "r") as fin:
        return fin.read().strip().split(" ")


def apply_button(n: int, button: str) -> int:
    # Handle "[A]"
    if (
        len(button) == 3
        and button[0] == "["
        and button[-1] == "]"
    ):
        k = int(button[1])
        return int(f"{n}{k}")
    # Handle "[*A]"
    elif button.startswith("[*"):
        k = int(button[2])
        return n * k
    # Handle "[/A]"
    elif button.startswith("[/"):
        k = int(button[2])
        return n // k
    # Handle "[A->B]"
    elif "->" in button:
        a, b = button[1:-1].split("->")
        return int(str(n).replace(a, b))
    # Handle "[oct]"
    elif button == "[oct]":
        return int(oct(n)[2:])
    # Handle "[bksp]"
    elif button == "[bksp]":
        if n < 10:
            return 0
        return int(str(n)[:-1])

    raise ValueError(f"Unknown button: '{button}'")


def solve_part_1(buttons: list[str]) -> int:
    nums = set()
    for btns3 in product(buttons, repeat=3):
        n = 0
        for btn in btns3:
            n = apply_button(n, btn)

        nums.add(n)

    return sum(nums)


def solve_part_2(buttons: list[str]) -> int:
    visited = set()

    q = [0]
    while q:
        n = q.pop(0)

        if n in visited:
            continue

        visited.add(n)

        for btn in buttons:
            k = apply_button(n, btn)
            if k >= 10_000:
                continue

            q.append(k)

    ans = sum(visited)
    return ans



def tests() -> None:
    buttons = [
        "[9]",
        "[*9]",
        "[/2]",
        "[1->9]",
        "[oct]",
        "[bksp]",
    ]

    assert solve_part_1(buttons) == 4268
    assert solve_part_2(buttons) == 35_332_647


def main() -> None:
    tests()

    data = read_data("data/input.txt")

    p1 = solve_part_1(data)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(data)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()