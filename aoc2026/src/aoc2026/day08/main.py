from math import isqrt


def part_1(lines: list[str]) -> int | str:
    seed, start, length = _parse(lines)
    constructed_string = _construct_word(seed, start, length)
    return "".join(constructed_string)


def part_2(lines: list[str]) -> int | str:
    seed, start, length = _parse(lines)
    constructed_string = _construct_word(seed, start + 100000000000000, length)
    return "".join(constructed_string)


def _construct_word(seed: str, start_pos: int, length: int):
    return "".join(_get_letter_at(seed, start_pos + i) for i in range(length))


def _get_letter_at(seed: str, wanted_pos: int) -> str:

    cur_len = len(seed)

    while wanted_pos > cur_len:
        r = (isqrt(8 * (wanted_pos - cur_len) - 7) + 1) // 2
        previous_length = cur_len + r * (r - 1) // 2

        wanted_pos = 2 * r - (wanted_pos - previous_length)

    return seed[wanted_pos - 1]


def _parse(lines: list[str]) -> tuple[str, int, int]:
    seed = _get_part(lines[0])
    start = int(_get_part(lines[1]))
    length = int(_get_part(lines[2]))

    return seed, start, length


def _get_part(line: str) -> str:
    return line.split()[-1].strip()
