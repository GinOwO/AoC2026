import heapq
import re
import sys
from collections import deque
from itertools import count
from typing import Any, Deque, Dict, List, Tuple

dirs = ((0, 1), (1, 0), (-1, 0), (0, -1))


def bfsA(i: int, j: int, grid: List[List[str]]) -> int:
    q = deque()
    q.append((i, j, 0))
    visited = set()
    while len(q) > 0:
        x, y, cost = q.popleft()
        if (x, y) in visited:
            continue
        visited.add((x, y))
        if grid[x][y] == "S":
            return cost
        for dx, dy in dirs:
            if (
                0 <= dx + x < len(grid)
                and 0 <= dy + y < len(grid[0])
                and grid[dx + x][dy + y] != "#"
            ):
                q.append((x + dx, y + dy, cost + 1))
    return int(1e9)


def solveA(input: List[Any], raw_input: List[str]):
    ans = 1
    for grid in input:
        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "@":
                    q = bfsA(i, j, grid)
                    if q == 1e9:
                        raise
                    res += q
        ans *= res
    print(ans)


def astarB(
    robots: List[Tuple[int, int]],
    shelters: List[Tuple[int, int]],
    grid: List[List[str]],
) -> int:
    R, C = len(grid), len(grid[0])

    dist: Dict[Tuple[int, int], int] = {}
    q: Deque[Tuple[int, int]] = deque()

    for s in shelters:
        dist[s] = 0
        q.append(s)

    while q:
        x, y = q.popleft()

        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < R
                and 0 <= ny < C
                and grid[nx][ny] != "#"
                and (nx, ny) not in dist
            ):
                dist[(nx, ny)] = dist[(x, y)] + 1
                q.append((nx, ny))

    heuristic = lambda state: max(dist[p] for p in state)

    def neighbors(state):
        for dx, dy in dirs:
            yield tuple(
                (
                    (x + dx, y + dy)
                    if (
                        0 <= x + dx < R
                        and 0 <= y + dy < C
                        and grid[x + dx][y + dy] != "#"
                    )
                    else (x, y)
                )
                for x, y in state
            )

    start = tuple(robots)

    pq = []
    tie = count()
    heapq.heappush(pq, (heuristic(start), 0, next(tie), start))
    best = {start: 0}

    while pq:
        f, g, _, state = heapq.heappop(pq)
        if g != best[state]:
            continue

        if all(grid[x][y] == "S" for x, y in state):
            return g

        for nxt in neighbors(state):
            ng = g + 1
            if ng < best.get(nxt, float("inf")):
                best[nxt] = ng
                nf = ng + heuristic(nxt)
                heapq.heappush(pq, (nf, ng, next(tie), nxt))

    return int(1e9)


def solveB(input: List[Any], raw_input: List[str]):
    ans = 1
    for grid in input:
        robots, shelters = [], []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "@":
                    robots.append((i, j))
                elif grid[i][j] == "S":
                    shelters.append((i, j))
        ans *= astarB(robots, shelters, grid)
    print(ans)


def preprocess(input: List[str]):
    inp = [[]]
    for i in input:
        if i == "":
            inp.append([])
            continue
        inp[-1].append(list(i))
    return inp


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
