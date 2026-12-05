from aoc2026.day05.main import part_1, part_2

EXAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def test_part_1_example() -> None:
    assert part_1([EXAMPLE]) == 4268


def test_part_2_example() -> None:
    assert part_2([EXAMPLE]) == 35332647
