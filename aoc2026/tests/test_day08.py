from aoc2026.day08.main import part_1, part_2

EXAMPLE = [
    "Seed: abcde",
    "Password start: 60",
    "Password length: 8",
]


def test_part_1_example() -> None:
    assert part_1(EXAMPLE) == "dceacbed"


def test_part_2_example() -> None:
    assert part_2(EXAMPLE) == "edebcaac"
