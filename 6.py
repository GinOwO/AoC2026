import sys
from collections import defaultdict, deque
from typing import Dict, List, Set, Tuple
from itertools import product

ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def solveA(coords: Dict[int, Tuple[int, int]], raw_input: List[str]):
    for node, (r, c) in coords.items():
        if (r, c) == (20, 20):
            print(node)
            return
    raise


def solveB(coords: Dict[int, Tuple[int, int]], raw_input: List[str]):
    for swap in (False, True):
        for sx, sy in product((-1, 1), (-1, 1)):
            transform = lambda coord: (sx * coord[not swap], sy * coord[swap])

            tx0, ty0 = transform(coords[1])
            dx, dy = ANCHORS[1][0] - tx0, ANCHORS[1][1] - ty0
            valid = True

            for node in (2, 3):
                x, y = transform(coords[node])
                if (x + dx, y + dy) != ANCHORS[node]:
                    valid = False
                    break

            if valid:
                x, y = transform(coords[2026])
                print(f"{x + dx},{y + dy}")
                return
    raise


def bfs(graph: Dict[int, Set[int]], start: int):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def preprocess(input: List[str]) -> Dict[int, Tuple[int, int]]:
    graph = defaultdict(set)

    for line in input:
        u, v = line.split("-")
        u = int(u)
        for j in v.split(","):
            j = int(j)
            graph[u].add(j)
            graph[j].add(u)

    corners = sorted(u for u in graph if len(graph[u]) == 2)
    dist0 = bfs(graph, corners[0])
    dist1 = bfs(graph, [c for c in corners if c != corners[0] and dist0[c] == 40][0])
    return {u: (r := (dist0[u] - dist1[u] + 40) // 2, dist0[u] - r) for u in graph}


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines() if i.strip()]
    graph = preprocess(raw_input)
    solveA(graph, raw_input)
    print()
    solveB(graph, raw_input)
