"""Day 06"""


def read_data(path: str) -> list[str]:
    with open(path, "r") as fin:
        return fin.read().strip().split("\n")


def parse_graph(lines: list[str]) -> tuple[
    set[int], 
    list[tuple[int, int]], 
    dict[int, list[int]],
]:
    edges = []

    for line in lines:
        src, dsts = line.split("-")
        for dst in dsts.split(","):
            edges.append((int(src), int(dst)))

    nodes = {node for src, dst in edges for node in (src, dst)}

    # build bi-directional edges
    adj = {node: [] for node in nodes}
    for src, dst in edges:
        adj[src].append(dst)
        adj[dst].append(src)

    return nodes, edges, adj


def solve_part_1(lines: list[str]) -> int:
    nodes, edges, adj = parse_graph(lines)

    degrees = {node: 0 for node in nodes}
    for src, dst in edges:
        degrees[src] += 1
        degrees[dst] += 1

    # identify corner nodes
    corners = [node for node, deg in degrees.items() if deg == 2]

    # bfs from each corner
    dists = {corner: {} for corner in corners}

    for corner in corners:
        visited = set()
        q = [(0, corner)]
        while q:
            dist, node = q.pop(0)

            if node in visited:
                continue

            visited.add(node)
            dists[corner][node] = dist

            for dst in adj[node]:
                q.append((dist + 1, dst))

    # find node that is equally apart from each corner
    central_node = None
    for node in nodes:
        ds = {dists[corner][node] for corner in corners}
        if len(ds) == 1:
            assert central_node is None
            central_node = node

    return central_node


def solve_part_2(lines: list[str]) -> int:
    pass


def tests() -> None:
    lines = read_data("data/example.txt")
    assert solve_part_1(lines) == 6
    assert solve_part_2(lines) == None


def main() -> None:
    tests()

    data = read_data("data/input.txt")

    p1 = solve_part_1(data)
    print(f"Part 1: {p1}")

    p2 = solve_part_2(data)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()