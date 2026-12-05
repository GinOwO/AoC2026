import re
import sys
from typing import List, Any


def helperA(value: int, depth: int, choices: List[Any]) -> List[int]:
    if depth == 3:
        return [value]
    res = []
    for fn in choices:
        x = fn(value)
        if x:
            res += helperA(x, depth + 1, choices)
    return res


def solveA(input: List[Any], raw_input: List[str]):
    print(sum(set(helperA(0, 0, input))))


def helperB(value: int, choices: List[Any]) -> set[int]:
    res = set()
    stack = [value]

    while stack:
        val = stack.pop()
        res.add(val)

        for fn in reversed(choices):
            x = fn(val)
            if 0 < x < 10000 and x not in res:
                stack.append(x)

    return res


def solveB(input: List[Any], raw_input: List[str]):
    print(sum(helperB(0, input)))


def preprocess(input: List[str]):
    ops = []
    input = input[0].split()
    for x in input:
        x = x[1 : len(x) - 1]
        if x[0] == "*":
            ops.append(lambda k, n=int(x[1:]): k * n)
        elif x[0] == "/":
            ops.append(lambda k, n=int(x[1:]): k // n)
        elif x == "bksp":
            ops.append(lambda k: k // 10)
        elif x == "oct":
            ops.append(lambda k: int(oct(k)[2:]))
        else:
            q = x.find("->")
            if q == -1:
                ops.append(lambda k, n=int(x): k * 10 + n)
            else:
                a, b = x[:q], x[q + 2 :]
                ops.append(lambda k, a=a, b=b: int(str(k).replace(a, b)))
    return ops


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
