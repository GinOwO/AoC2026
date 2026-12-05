import re
import sys
from typing import List, Any


def solveA(input: List[Any], raw_input: List[str]):
    ans = 0
    for i in range(len(input)):
        for j in range(len(input[i])):
            if input[i][j] == "#":
                for k in range(j + 1, len(input[i])):
                    if input[i][k] == "#":
                        dist = k - j
                        ans += (
                            i + dist < len(input)
                            and input[i + dist][j] == "#"
                            and input[i + dist][k] == "#"
                        )
    print(ans)


def solveB(input: List[Any], raw_input: List[str]):
    ans = set()
    n = len(input)
    m = len(input[0])

    for i in range(n):
        for j in range(m):
            if input[i][j] == "#":
                for k in range(n):
                    for p in range(m):
                        if k == 0 and p == 0:
                            continue
                        q = i + k
                        r = j + p
                        s = i + k + p
                        t = j + p - k
                        u = i + p
                        v = j - k

                        if (
                            0 <= q < n
                            and 0 <= r < m
                            and 0 <= s < n
                            and 0 <= t < m
                            and 0 <= u < n
                            and 0 <= v < m
                        ):
                            if input[q][r] == input[s][t] == input[u][v] == "#":
                                ans.add(frozenset([(i, j), (q, r), (s, t), (u, v)]))

    print(len(ans))


def preprocess(input: List[str]):
    return input


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
