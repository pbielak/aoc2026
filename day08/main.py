"""Day 08"""

T_input = tuple[str, int, int]


def read_data(path: str) -> T_input:
    with open(path, "r") as fin:
        parts = [
            line.split(": ")[1]
            for line in fin.read().strip().split("\n")
        ]
        return parts[0], int(parts[1]), int(parts[2])


def solve_part_1(data: T_input) -> str:
    s, pos, pass_len = data

    n = 1
    while len(s) < pos + pass_len:
        s += s[n-1:2*n-1][::-1]
        n += 1

    return s[pos - 1:pos - 1 + pass_len]


def solve_part_2(data: T_input) -> int:
    seed, pos, pass_len = data

    pos += 100_000_000_000_000

    # k(n) = len(seed) + n*(n-1)/2: length BEFORE step n.
    # step n contains idx when k(n) < idx <= k(n+1).
    # Find the largest n with k(n) < idx. For integer positions:
    # len(seed) + n*(n-1)/2 <= idx - 1
    # n^2 - n - 2*(idx - len(seed) - 1) <= 0
    # With x = idx - len(seed) => delta = (-1)**2 - 4*1*(-2)*(x - 1)
    # delta = 1 + 8 * (x - 1) = 8 * x - 7.
    # Thus n = floor((1 + sqrt(8 * x - 7))/2)

    import math

    def L(n: int) -> int:
        return n * (n + 1) // 2

    def min_n(x):
        return (math.isqrt(8 * x - 7) + 1) // 2

    passwd = ""
    for idx in range(pos, pos + pass_len):
        while idx > len(seed):
            lower_n = min_n(idx - len(seed))
            total_len = L(lower_n) + len(seed)
            offset = total_len - idx
            idx = lower_n + offset
        passwd += seed[idx - 1]

    return passwd


def tests() -> None:
    data = read_data("data/example.txt")
    assert solve_part_1(data) == "dceacbed"
    assert solve_part_2(data) == "edebcaac"


def main() -> None:
    tests()

    data = read_data("data/input.txt")

    p1 = solve_part_1(data)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(data)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
