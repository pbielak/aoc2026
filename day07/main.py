"""Day 07"""
import sympy as sym


def read_data(path: str) -> list[str]:
    with open(path, "r") as fin:
        return fin.read().strip().split("\n")


def parse_instructions(data: list[str], target_key: str) -> tuple[int, int]:
    pos = {}

    # Extract all known locations
    for line in data:
        if "is at" in line:
            key, pos_raw = line.split(" is at ")
            x, y = pos_raw.split(",")
            pos[key] = (int(x), int(y))

    lines = [line for line in data if "is at" not in line]
    while target_key not in pos:
        idx_to_remove = []
        for idx, line in enumerate(lines):
            # Handle "<KEY> is <DX,DY> from <REF_KEY>"
            if "from" in line:
                key, _, offset, _, ref_key = line.split(" ")
                if ref_key not in pos:
                    continue

                dx, dy = offset.split(",")
                pos[key] = (
                    pos[ref_key][0] + int(dx),
                    pos[ref_key][1] + int(dy),
                )
                idx_to_remove.append(idx)
            # Handle "<KEY> is between <REF_KEY1> and <REF_KEY2>"
            elif "between" in line:
                key, _, _, ref_key1, _, ref_key2 = line.split(" ")

                if ref_key1 not in pos or ref_key2 not in pos:
                    continue

                x1, y1 = pos[ref_key1]
                x2, y2 = pos[ref_key2]

                pos[key] = ((x1 + x2) // 2, (y1 + y2) // 2)
                idx_to_remove.append(idx)

        lines = [
            line
            for idx, line in enumerate(lines)
            if idx not in idx_to_remove
        ]

    return pos[target_key]


def solve_part_1(data: list[str]) -> tuple[int, int]:
    return parse_instructions(data, target_key="SHOVEL")


def solve_part_2(data: list[str]) -> int:
    # Find all keys
    keys = set()
    for line in data:
        p = line.split(" ")
        if "is at" in line:
            keys.add(p[0])
        if "from" in line:
            keys.add(p[0])
            keys.add(p[-1])
        elif "between" in line:
            keys.add(p[0])
            keys.add(p[-1])
            keys.add(p[-3])

    keys = [
        k
        for key in sorted(keys)
        for k in (f"{key}_x", f"{key}_y")
    ]
    k2i = dict(zip(keys, range(len(keys))))

    symbols = sym.symbols(",".join(keys))

    eqs = []
    for line in data:
        # Skip lines "<KEY> is at <X,Y>"
        if "is at" in line:
            key, pos_raw = line.split(" is at ")
            x, y = pos_raw.split(",")
            eqs.extend([
                sym.Eq(symbols[k2i[f"{key}_x"]], int(x)),
                sym.Eq(symbols[k2i[f"{key}_y"]], int(y)),
            ])
        # Handle "<KEY> is <DX,DY> from <REF_KEY>"
        elif "from" in line:
            key, _, offset, _, ref_key = line.split(" ")
            dx, dy = offset.split(",")
            eqs.extend([
                sym.Eq(
                    symbols[k2i[f"{key}_x"]],
                    int(dx) + symbols[k2i[f"{ref_key}_x"]],
                ),
                sym.Eq(
                    symbols[k2i[f"{key}_y"]],
                    int(dy) + symbols[k2i[f"{ref_key}_y"]],
                ),
            ])
        # Handle "<KEY> is between <REF_KEY1> and <REF_KEY2>"
        elif "between" in line:
            key, _, _, ref_key1, _, ref_key2 = line.split(" ")

            eqs.extend([
                sym.Eq(
                    2 * symbols[k2i[f"{key}_x"]],
                    symbols[k2i[f"{ref_key1}_x"]] + symbols[k2i[f"{ref_key2}_x"]],
                ),
                sym.Eq(
                    2* symbols[k2i[f"{key}_y"]],
                    symbols[k2i[f"{ref_key1}_y"]] + symbols[k2i[f"{ref_key2}_y"]],
                ),
            ])

    res = sym.solve(eqs, symbols)
    x = res[symbols[k2i["X_x"]]]
    y = res[symbols[k2i["X_y"]]]
    return x, y


def tests() -> None:
    data = read_data("data/example.txt")
    assert solve_part_1(data) == (10_185, 13_797)


def main() -> None:
    tests()

    data = read_data("data/input.txt")

    p1 = solve_part_1(data)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(data)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()