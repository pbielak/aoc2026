"""Day 02"""
from collections import Counter


WAYPOINTS = "roygbv"


def read_program(path: str) -> str:
    with open(path, "r") as fin:
        return fin.read().strip()


def compute_dx(next_waypoint: str, curr_waypoint: str) -> int:
    next_idx = WAYPOINTS.index(next_waypoint)
    curr_idx = WAYPOINTS.index(curr_waypoint)

    if next_idx > curr_idx:
        return next_idx - curr_idx
    else:
        return len(WAYPOINTS) - curr_idx + next_idx


def solve_part_1(program: str) -> int:
    state = "r"
    dist = 0
    for c in program:
        dist += compute_dx(c, state)
        state = c

    return dist


def solve_part_2(program: str) -> int:
    best_next = {}

    for c in WAYPOINTS:
        best_next[c] = sorted(
            set(program),
            key=lambda w: compute_dx(w, c),
            reverse=True,
        )

    left_waypoints = dict(Counter(program))

    new_program = ""
    state = "r"
    for c in program:
        opts = [w for w in best_next[state] if left_waypoints[w] > 0]
        state = opts[0]
        new_program += state
        left_waypoints[state] -= 1

    return solve_part_1(new_program)


def tests() -> None:
    assert solve_part_1("obbvb") == 16
    assert solve_part_1("roygbv") == 11
    assert solve_part_1("vbgyor") == 30
    assert solve_part_1("vvvvvv") == 35

    assert solve_part_2("rybryb") == 32
    assert solve_part_2("vrvbvg") == 33
    assert solve_part_2("groovyyoyo") == 55
    assert solve_part_2("roygbvroygbvroygbv") == 103


def main() -> None:
    tests()

    program = read_program("data/input.txt")

    p1 = solve_part_1(program)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(program)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()