import re
import sys
from typing import List, Any


def helper(code: str) -> int:
    for size in range(1, len(code) + 1):
        s = list(code[:size])
        possible = True
        for j in range(len(code)):
            if s[j % size] == "?":
                s[j % size] = code[j]
            elif s[j % size] == code[j] or code[j] == "?":
                continue
            else:
                possible = False
                break
        if possible:
            return size
    raise


def solveA(input: List[Any], raw_input: List[str]):
    cost = 0
    for i in input:
        cost += helper(i)
    print(cost)


def solveB(input: List[Any], raw_input: List[str]):
    print(helper("".join(input)))


def preprocess(input: List[str]):
    return input


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
