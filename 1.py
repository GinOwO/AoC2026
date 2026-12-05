import re
import sys
from typing import List, Any
from collections import Counter


def solveA(input: List[Any], raw_input: List[str]):
    print(input[0] * input[1] * input[2])


def solveB(input: List[Any], raw_input: List[str]):
    print(input[-1] * input[-2] * input[-3])


def preprocess(input: List[str]):
    return [int(x[0]) for x in Counter(input).most_common()]


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
