import re
import sys
from typing import List, Any, Tuple


class Interpreter:
    """
    P := S $

    S := E |
        E C

    E := 'acc' '+' N
        | N '-' 'acc'

    C := 'if' 'acc' '<' N
        | 'if' 'acc' '>' N

    N := [0-9]+ | '-' [0-9]+
    """

    ADD = lambda acc, N: acc + N
    SUB = lambda acc, N: N - acc

    def __init__(self, acc=0) -> None:
        self.acc = acc
        self.temp = 0
        self.cond = True
        self.op: Any = None

        self.pos = 0
        self.stmt: List[str] = []

    def parse(self, P: List[str]):
        self.temp = 0
        self.cond = True
        self.op = None

        self.pos = 0
        self.stmt = P

        self.S()
        assert len(P) == self.pos

    def S(self):
        self.E()
        if len(self.stmt) != self.pos:
            self.C()
        if self.cond:
            self.acc = self.op(self.acc, self.temp)

    def E(self):
        if self.stmt[self.pos] == "acc":
            self.pos += 1
            assert self.stmt[self.pos] == "+"
            self.pos += 1
            self.op = Interpreter.ADD
            self.temp = self.N()
        else:
            self.temp = self.N()
            assert self.stmt[self.pos] == "-"
            self.pos += 1
            assert self.stmt[self.pos] == "acc"
            self.op = Interpreter.SUB
            self.pos += 1

    def C(self):
        assert self.stmt[self.pos] == "if"
        self.pos += 1
        assert self.stmt[self.pos] == "acc"
        self.pos += 1
        if self.stmt[self.pos] == ">":
            op = lambda N, acc=self.acc: acc > N
        elif self.stmt[self.pos] == "<":
            op = lambda N, acc=self.acc: acc < N
        else:
            raise
        self.pos += 1
        N = self.N()
        self.cond = op(N)

    def N(self) -> int:
        assert self.stmt[self.pos].isnumeric
        N = int(self.stmt[self.pos])
        self.pos += 1
        return N


def solveA(input: List[List[str]], raw_input: List[str]):
    interpreter = Interpreter(2026)
    for i in input:
        interpreter.parse(i)
    print(interpreter.acc)


def normalize(intervals: List[Tuple[int, int]]):
    if not intervals:
        return []

    intervals.sort()
    result = [intervals[0]]

    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = result[-1]

        if lo <= prev_hi + 1:
            result[-1] = (prev_lo, max(prev_hi, hi))
        else:
            result.append((lo, hi))

    return result


def clip(intervals, lo=None, hi=None):
    result = []

    for a, b in intervals:
        if lo is not None:
            a = max(a, lo)

        if hi is not None:
            b = min(b, hi)

        if a <= b:
            result.append((a, b))

    return result


def solveB(input: List[List[str]], raw_input: List[str]):
    intervals = [(2026, 2026)]

    for stmt in input[::-1]:
        if stmt[0] == "acc":
            X = int(stmt[2])
            inverse = [(lo - X, hi - X) for lo, hi in intervals]
        else:
            X = int(stmt[0])
            inverse = [(X - hi, X - lo) for lo, hi in intervals]

        if len(stmt) == 3:
            intervals = normalize(inverse)
            continue

        Y = int(stmt[6])
        cond = stmt[5]

        if cond == "<":
            executed = clip(inverse, hi=Y - 1)
            skipped = clip(intervals, lo=Y)
        else:
            executed = clip(inverse, lo=Y + 1)
            skipped = clip(intervals, hi=Y)
        intervals = normalize(executed + skipped)

    print(sum(hi - lo + 1 for lo, hi in intervals))


def preprocess(input: List[str]):
    return [[j for j in i.split()[2:]] for i in input]


if __name__ == "__main__":
    raw_input = [i for i in sys.stdin.read().splitlines()]
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
