import re
import sys
from typing import Any, List

import z3


def solveA(model: Any, raw_input: List[str]):
    P = lambda name: z3.Reals(f"{name}_x {name}_y")
    print(",".join(model[v].as_string() for v in P("SHOVEL")))


def solveB(model: Any, raw_input: List[str]):
    P = lambda name: z3.Reals(f"{name}_x {name}_y")
    print(",".join(model[v].as_string() for v in P("X")))


def preprocess(input: List[str]) -> Any:
    s = z3.Solver()
    P = lambda name: z3.Reals(f"{name}_x {name}_y")

    for instruction in input:
        match instruction.split():
            case [a, "is", "at", xy]:
                s.add(*(p == int(v) for p, v in zip(P(a), xy.split(","))))

            case [a, "is", d, "from", b]:
                s.add(*(p == q + int(v) for p, q, v in zip(P(a), P(b), d.split(","))))

            case [a, "is", "between", b, "and", c]:
                s.add(*(2 * p == q + r for p, q, r in zip(P(a), P(b), P(c))))

            case _:
                raise

    assert s.check() == z3.sat
    return s.model()


if __name__ == "__main__":
    raw_input = sys.stdin.read().splitlines()
    input = preprocess(raw_input)
    solveA(input, raw_input)
    print()
    solveB(input, raw_input)
