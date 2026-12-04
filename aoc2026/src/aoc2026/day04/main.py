def part_1(lines: list[str]) -> int | str:

    result = sum([_evaluate(line) for line in lines])

    return result


def part_2(lines: list[str]) -> int | str:
    line = "".join(lines)
    result = _evaluate(line)
    return result


def _evaluate(line: str) -> int:
    for i in range(1, len(line) + 1):
        possible = True
        for j in range(i):
            printer_set = set(line[j::i]) - {"?"}
            if len(printer_set) > 1:
                possible = False
                break

        if possible:
            return i

    return -1
