import pytest

from aoc2026.day02.main import part_1, part_2

EXAMPLES: list[str] = []


@pytest.mark.parametrize(
    "test_input,expected_output",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part_1_example(test_input: str, expected_output: int) -> None:
    assert part_1([test_input]) == expected_output


@pytest.mark.parametrize(
    "test_input,expected_output",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part_2_example(test_input: str, expected_output: int) -> None:
    assert part_2([test_input]) == expected_output
