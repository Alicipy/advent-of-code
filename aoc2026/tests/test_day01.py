from aoc2026.day01.main import part_1, part_2

EXAMPLE: str = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_part_1_example() -> None:
    assert part_1(EXAMPLE.splitlines()) == 186276


def test_part_2_example() -> None:
    assert part_2(EXAMPLE.splitlines()) == 193050
