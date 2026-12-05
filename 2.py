import re
import sys
from typing import List, Any

path = "roygbv"


def helper(s: List[Any]):
    cost = 0
    idx = 0
    for i in s:
        x = path.find(i, idx + 1)
        if x == -1:
            cost += len(path) - idx
            idx = path.find(i)
            cost += idx
        else:
            cost += x - idx
            idx = x
    return cost


def solveA(input: List[Any], raw_input: List[str]):
    print(helper(input))


def solveB(input: List[Any], raw_input: List[str]):
    weights = {"r": 1, "o": 6, "y": 5, "g": 4, "b": 3, "v": 2}
    print(helper(sorted(input, key=lambda x: weights[x])))


def preprocess(input: List[str]):
    return list(input[0])


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
