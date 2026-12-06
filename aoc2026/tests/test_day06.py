from aoc2026.day06.main import part_1, part_2

EXAMPLE = [
    "7-8",
    "6-9,8",
    "1-4,6",
    "5-7,6,2",
    "9-2,4",
    "3-1",
    "8-3",
]


def test_part_1_example() -> None:
    assert part_1(EXAMPLE) == 6


def test_part_2_example() -> None:
    assert part_2(EXAMPLE, ((11, 20), (10, 22), (12, 20)), 7) == "12,22"
