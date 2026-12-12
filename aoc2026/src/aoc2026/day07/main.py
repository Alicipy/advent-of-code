import re

from sympy import Expr, FiniteSet, Tuple, linsolve, symbols


def part_1(lines: list[str]) -> int | str:
    return _solve(lines, "SHOVEL")


def part_2(lines: list[str]) -> int | str:
    return _solve(lines, "X")


def _solve(lines: list[str], search_for: str) -> str:
    expressions = [x for line in lines for x in _parse_line(line)]
    variables = list({var for expr in expressions for var in expr.free_symbols})
    pos_sx = variables.index(symbols(search_for + "x"))
    pos_sy = variables.index(symbols(search_for + "y"))

    solutions = linsolve(expressions, variables)
    assert isinstance(solutions, FiniteSet)
    (result,) = solutions
    assert isinstance(result, Tuple)

    return f"{result[pos_sx]},{result[pos_sy]}"


def _parse_line(line: str) -> list[Expr]:

    if m := re.match(r"^(.+) is at (.+),(.+)$", line):
        var, x, y = m[1], int(m[2]), int(m[3])
        varx = symbols(var + "x")
        vary = symbols(var + "y")
        return [
            (varx - x),
            (vary - y),
        ]
    elif m := re.match(r"^(.+) is (.+),(.+) from (.+)$", line):
        var1, dx, dy, var2 = m[1], int(m[2]), int(m[3]), m[4]
        var1x = symbols(var1 + "x")
        var2x = symbols(var2 + "x")
        var1y = symbols(var1 + "y")
        var2y = symbols(var2 + "y")
        return [
            (var2x + dx - var1x),
            (var2y + dy - var1y),
        ]
    elif m := re.match(r"^(.+) is between (.+) and (.+)$", line):
        var1, var2, var3 = m[1], m[2], m[3]
        var1x = symbols(var1 + "x")
        var2x = symbols(var2 + "x")
        var3x = symbols(var3 + "x")
        var1y = symbols(var1 + "y")
        var2y = symbols(var2 + "y")
        var3y = symbols(var3 + "y")
        return [
            (var1x * 2 - var2x - var3x),
            (var1y * 2 - var2y - var3y),
        ]

    raise ValueError(line)
