import re
import sys
from typing import Any, List, Tuple

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

sys.setrecursionlimit(1000000)

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))

SHAPES = {"|": {0, 2}, "-": {1, 3}, "F": {1, 2}, "7": {2, 3}, "L": {0, 1}, "J": {0, 3}}


def calculate(grid: List[List[str]]) -> int:
    return sum(
        COST[tile] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, tile in enumerate(row)
        if tile in COST
    )


def solveA(grid: List[Any], raw_input: List[str]) -> None:
    R, C = len(grid), len(grid[0])
    board = [row[:] for row in grid]

    def valid(r: int, c: int, shape: str) -> bool:
        for d, (dr, dc) in enumerate(DIRS):
            nr, nc = r + dr, c + dc
            connected = d in SHAPES[shape]

            if not (0 <= nr < R and 0 <= nc < C):
                if connected:
                    return False
                continue

            neighbor = board[nr][nc]

            if neighbor == "#":
                if connected:
                    return False
            elif neighbor != ".":
                if connected != ((d + 2) % 4 in SHAPES[neighbor]):
                    return False

        return True

    changed = True

    while changed:
        changed = False

        for r in range(R):
            for c in range(C):
                if board[r][c] != ".":
                    continue

                possible = [s for s in SHAPES if valid(r, c, s)]

                if len(possible) == 1:
                    board[r][c] = possible[0]
                    changed = True

    print(calculate(board))


def solveB(grid: List[Any], raw_input: List[str]) -> None:
    R, C = len(grid), len(grid[0])

    cells = [(r, c) for r in range(R) for c in range(C) if grid[r][c] != "#"]

    n = len(cells)
    ids = {p: i for i, p in enumerate(cells)}

    edges = []

    for r, c in cells:
        u = ids[(r, c)]

        for d in (1, 2):
            dr, dc = DIRS[d]
            p = (r + dr, c + dc)

            if p in ids:
                edges.append((u, ids[p], d, (d + 2) % 4))

    m = len(edges)
    nv = 3 * m

    if n == 0 or m == 0:
        raise Exception("No solution")

    lb = np.zeros(nv)
    ub = np.ones(nv)

    ub[m:] = n - 1

    integrality = np.zeros(nv, dtype=int)
    integrality[:m] = 1

    rows = []
    cols = []
    data = []

    lower = []
    upper = []

    def add_constraint(entries: List[Tuple[int, float]], lo: float, hi: float) -> None:
        row = len(lower)

        for col, value in entries:
            rows.append(row)
            cols.append(col)
            data.append(value)

        lower.append(lo)
        upper.append(hi)

    fixed = {}

    for e, (u, v, du, dv) in enumerate(edges):
        ru, cu = cells[u]
        rv, cv = cells[v]

        a = grid[ru][cu]
        b = grid[rv][cv]

        expected = []

        if a != ".":
            expected.append(du in SHAPES[a])

        if b != ".":
            expected.append(dv in SHAPES[b])

        if expected and any(x != expected[0] for x in expected):
            raise Exception("No solution")

        if expected:
            fixed[e] = int(expected[0])

    for e, value in fixed.items():
        lb[e] = value
        ub[e] = value

    degree_entries = [[] for _ in range(n)]

    for e, (u, v, _, _) in enumerate(edges):
        degree_entries[u].append((e, 1))
        degree_entries[v].append((e, 1))

    for u in range(n):
        add_constraint(degree_entries[u], 2, 2)

    flow_entries = [[] for _ in range(n)]

    for e, (u, v, _, _) in enumerate(edges):
        uv = m + 2 * e
        vu = uv + 1

        flow_entries[u].append((uv, -1))
        flow_entries[v].append((uv, 1))

        flow_entries[v].append((vu, -1))
        flow_entries[u].append((vu, 1))

        add_constraint([(uv, 1), (e, -(n - 1))], -np.inf, 0)

        add_constraint([(vu, 1), (e, -(n - 1))], -np.inf, 0)

    for u in range(n):
        rhs = -(n - 1) if u == 0 else 1
        add_constraint(flow_entries[u], rhs, rhs)

    A = coo_matrix((data, (rows, cols)), shape=(len(lower), nv)).tocsr()

    result = milp(
        c=np.zeros(nv),
        integrality=integrality,
        bounds=Bounds(lb, ub),  # type: ignore
        constraints=LinearConstraint(A, np.array(lower), np.array(upper)),  # type: ignore
        options={"disp": False},
    )

    if not result.success:
        raise Exception("No solution")

    connections = [[] for _ in range(n)]

    for e, x in enumerate(edges):
        u, v, *_ = x
        if result.x[e] > 0.5:
            connections[u].append(v)
            connections[v].append(u)

    repaired = [row[:] for row in grid]

    for u, (r, c) in enumerate(cells):
        dirs = set()

        for v in connections[u]:
            nr, nc = cells[v]

            for d, (dr, dc) in enumerate(DIRS):
                if (r + dr, c + dc) == (nr, nc):
                    dirs.add(d)

        for shape, shape_dirs in SHAPES.items():
            if dirs == shape_dirs:
                repaired[r][c] = shape
                break

    print(calculate(repaired))


def preprocess(input: List[str]) -> List[List[str]]:
    return [list(i) for i in input]


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
