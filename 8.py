import re
import sys
from math import sqrt
from typing import Any, List


def solveA(input: List[Any], raw_input: List[str]):
    s, i, j = input[0], 0, 1
    while len(s) < input[1] + input[2]:
        s += s[i : i + j][::-1]
        i += 1
        j += 1
    print(s[input[1] - 1 : input[1] + input[2] - 1])


def solveB(input: List[Any], raw_input: List[str]):
    input[1] += 100_000_000_000_000

    def helper(i):
        while i >= len(input[0]):
            idx = i - len(input[0])
            row = int(sqrt(8 * idx + 1) + 1) // 2
            offset = idx - row * (row - 1) // 2
            i = 2 * row - 2 - offset
        return input[0][i]

    s = "".join(map(helper, range(input[1] - 1, input[1] + input[2] - 1)))
    print(s)


def preprocess(input: List[str]):
    return [
        input[0].split(": ")[1],
        int(input[1].split(": ")[1]),
        int(input[2].split(": ")[1]),
    ]


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
