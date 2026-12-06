"""Day 06"""
from random import choice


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


def bfs(start_node: int, adj: dict[int, list[int]]) -> dict[int, int]:
    visited = set()
    dists = {}

    q = [(0, start_node)]
    while q:
        dist, node = q.pop(0)

        if node in visited:
            continue

        visited.add(node)
        dists[node] = dist

        for dst in adj[node]:
            q.append((dist + 1, dst))

    return dists


def solve_part_1(lines: list[str]) -> int:
    nodes, edges, adj = parse_graph(lines)

    # identify corner nodes
    degrees = {node: 0 for node in nodes}
    for src, dst in edges:
        degrees[src] += 1
        degrees[dst] += 1

    corners = [node for node, deg in degrees.items() if deg == 2]

    # bfs from each corner
    dists = {corner: bfs(corner, adj) for corner in corners}

    # find node that is equally apart from each corner
    central_node = None
    for node in nodes:
        ds = {dists[corner][node] for corner in corners}
        if len(ds) == 1:
            assert central_node is None
            central_node = node

    return central_node


def trilateration_manhattan(
    anchors: dict[int, tuple[int, int]],
    adj: dict[int, list[int]],
    target_id: int,
) -> list[tuple[int, int]]:
    # Trilateration for Manhattan distances

    _anchors = [
        (x, y, bfs(node_id, adj)[target_id])
        for node_id, (x, y) in anchors.items()
    ]

    u_min = max((x + y) - d for x, y, d in _anchors)
    u_max = min((x + y) + d for x, y, d in _anchors)

    v_min = max((x - y) - d for x, y, d in _anchors)
    v_max = min((x - y) + d for x, y, d in _anchors)

    corners = [
        (u_min, v_min),
        (u_min, v_max),
        (u_max, v_min),
        (u_max, v_max),
    ]

    candidates = set()
    for u, v in corners:
        x = (u + v) // 2
        y = (u - v) // 2

        if all(
            abs(x - x_i) + abs(y - y_i) == d_i
            for x_i, y_i, d_i in _anchors
        ):
            candidates.add((x, y))

    return list(candidates)


def solve_part_2(
    lines: list[str],
    anchor_pos: dict[int, tuple[int, int]],
    target_id: int,
) -> tuple[int, int]:
    nodes, _, adj = parse_graph(lines)

    current_anchors = anchor_pos.copy()
    while True:
        c = trilateration_manhattan(
            anchors=current_anchors,
            adj=adj,
            target_id=target_id,
        )

        if len(c) == 1:
            return c[0]

        candidate_nodes = [
            node
            for node in nodes
            if node not in current_anchors.keys() 
            and node != target_id
        ]

        while True:
            tmp_target = choice(candidate_nodes)
            c_next = trilateration_manhattan(
                anchors=current_anchors,
                adj=adj,
                target_id=tmp_target,
            )

            if len(c_next) == 1:
                current_anchors[tmp_target] = c_next[0]
                break


def tests() -> None:
    lines = read_data("data/example.txt")
    assert solve_part_1(lines) == 6

    anchor_pos = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    target_id = 7
    assert solve_part_2(lines, anchor_pos, target_id) == (12, 22)


def main() -> None:
    tests()

    data = read_data("data/input.txt")

    p1 = solve_part_1(data)
    print(f"Part 1: {p1}")

    anchor_pos = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target_id = 2026
    p2 = solve_part_2(data, anchor_pos, target_id)
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()