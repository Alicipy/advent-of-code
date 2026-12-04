import collections
import itertools
import typing

WAYPOINT_PATTERN = "roygbv"

GENERATED_WAYPOINTS = WAYPOINT_PATTERN * 10000


def part_1(lines: list[str]) -> int | str:
    line = lines[0]

    result = _evaluate(line)

    return result


def part_2(lines: list[str]) -> int | str:
    line = lines[0]
    possible_reordering = _generate_reorders(line)

    results = [_evaluate(reorder) for reorder in possible_reordering]

    return max(results)


def _evaluate(line: str) -> int:
    current_position = 0
    for p in line:
        current_position = GENERATED_WAYPOINTS.index(p, current_position + 1)

    return current_position


def _generate_reorders(line: str) -> typing.Generator[str]:
    counted_letters = list(collections.Counter(line).items())
    for perm in itertools.permutations(counted_letters):
        perm_line = "".join(entry[0] * entry[1] for entry in perm)
        yield perm_line
