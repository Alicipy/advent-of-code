from collections import Counter
from functools import reduce
from operator import itemgetter, mul


def part_1(lines: list[str]) -> int | str:
    numbers = _convert_to_numbers(lines)
    ordered_numbers = _construct_ordered_numbers(numbers)

    value = reduce(mul, ordered_numbers[:3])
    return value


def part_2(lines: list[str]) -> int | str:
    numbers = _convert_to_numbers(lines)
    ordered_numbers = _construct_ordered_numbers(numbers)

    value = reduce(mul, ordered_numbers[-3:])
    return value


def _convert_to_numbers(lines: list[str]) -> list[int]:
    return [int(line) for line in lines]


def _construct_ordered_numbers(numbers: list[int]) -> list[int]:
    counter = Counter(numbers)
    ordered = counter.most_common()
    return list(map(itemgetter(0), ordered))
