"""Day 03"""

def read_forest(path: str) -> list[str]:
    with open(path, "r") as fin:
        return fin.read().strip().split("\n")


def solve_part_1(forest: list[str]) -> int:
    squares = set()

    for row, line in enumerate(forest):
        idxs = [col for col, c in enumerate(line) if c == '#']
        idx_pairs = [(i, j) for i in idxs for j in idxs if j > i]

        for i, j in idx_pairs:
            dist = j - i

            tl_x, tl_y = i, row  # top left
            tr_x, tr_y = j, row  # top right
            bl_x, bl_y = i, row + dist  # bottom left
            br_x, br_y = j, row + dist  # bottom right

            if bl_y >= len(forest) or br_y >= len(forest):
                continue

            if forest[bl_y][bl_x] == "#" and forest[br_y][br_x] == "#":
                squares.add(((tl_x, tl_y), (tr_x, tr_y), (bl_x, bl_y), (br_x, br_y)))

    return len(squares)


def solve_part_2(forest: list[str]) -> int:
    R, C = len(forest), len(forest[0])

    squares = set()

    trees = [
        (row, col)
        for row, line in enumerate(forest)
        for col, c in enumerate(line)
        if c == "#"
    ]

    idx_pairs = [(i, j) for i in range(len(trees)) for j in range(len(trees)) if j > i]

    for i, j in idx_pairs:
        Ay, Ax = trees[i]
        By, Bx = trees[j]

        dist_x = Bx - Ax
        dist_y = By - Ay

        Cx, Cy = Ax - dist_y, Ay + dist_x
        Dx, Dy = Bx - dist_y, By + dist_x

        if not (0 <= Cx < C) or not (0 <= Cy < R) or not (0 <= Dx < C) or not (0 <= Dy < R):
            continue

        if forest[Cy][Cx] == "#" and forest[Dy][Dx] == "#":
            S = sorted([(Ax, Ay), (Bx, By), (Cx, Cy), (Dx, Dy)])
            squares.add(tuple(S))

    return len(squares)


def tests() -> None:
    # part 1
    # single squares
    for inp in [
        "#...#\n.....\n.....\n.....\n#...#",
        ".#..#\n.....\n.....\n.#..#\n.....",
        ".....\n.....\n.##..\n.##..\n.....",
        "#.###\n.##.#\n##.##\n.#.#.\n.##.#",
    ]:
        assert solve_part_1(inp.split("\n")) == 1

    # two squares
    for inp in [
        "#..#\n.##.\n.##.\n#..#",
        "#...#\n.....\n..#.#\n.....\n#.#.#",
        "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
        ".##..\n.##.#\n.....\n#.##.\n..##.",
    ]:
        assert solve_part_1(inp.split("\n")) == 2

    # five squares
    inp5 = "#.#.#\n.....\n#.#.#\n.....\n#.#.#"
    assert solve_part_1(inp5.split("\n")) == 5

    # thirty squares
    inp30 = "#####\n#####\n#####\n#####\n#####"
    assert solve_part_1(inp30.split("\n")) == 30

    # part 2
    # single squares
    for inp in [
        "#...#\n.....\n.....\n.....\n#...#",
        ".#...\n....#\n.....\n#....\n...#.",
        "..#..\n.....\n#...#\n.....\n..#..",
        "....#..\n.......\n#......\n.......\n......#\n.......\n..#....",
    ]:
        assert solve_part_2(inp.split("\n")) == 1

    # six squares
    for inp6 in [
        "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#",
        "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
    ]:
        assert solve_part_2(inp6.split("\n")) == 6

    # five squares
    inp5 = "#.###\n.##.#\n##.##\n.#.#.\n.##.#"
    assert solve_part_2(inp5.split("\n")) == 5

    # 196 squares
    inp196 = "#######\n#######\n#######\n#######\n#######\n#######\n#######"
    assert solve_part_2(inp196.split("\n")) == 196


def main() -> None:
    tests()

    program = read_forest("data/input.txt")

    p1 = solve_part_1(program)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(program)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()