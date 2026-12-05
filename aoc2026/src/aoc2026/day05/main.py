from collections.abc import Callable

type ButtonExpression = Callable[[int], int]


def part_1(lines: list[str]) -> int | str:
    return _solve(lines, 3)


def part_2(lines: list[str]) -> int | str:
    return _solve(lines, 20)


def _solve(lines: list[str], max_buttons: int) -> int:
    button_labels = lines[0].split(" ")
    button_expressions = [_parse_button_labels(button_label) for button_label in button_labels]

    constructed_numbers = _construct_numbers_based_on_button_expressions(
        button_expressions, max_buttons=max_buttons
    )
    result = sum(constructed_numbers)

    return result


def _parse_button_labels(button_labels: str) -> ButtonExpression:
    button_label = button_labels[1:-1]
    if button_label.isdigit():
        number = int(button_label)
        return lambda p: 10 * p + number
    elif button_label.startswith("*"):
        number = int(button_label[1:])
        return lambda p: p * number
    elif button_label.startswith("/"):
        number = int(button_label[1:])
        return lambda p: p // number
    elif "->" in button_label:
        start, end = button_label.split("->")
        return lambda p: int(str(p).replace(start, end))
    elif button_label == "oct":
        return lambda p: int(oct(p)[2:])
    elif button_label == "bksp":
        return lambda p: p // 10

    raise ValueError(f"Unknown button label: {button_label}")


def _construct_numbers_based_on_button_expressions(
    button_expressions: list[ButtonExpression], max_buttons
) -> set[int]:

    result = set()

    current_step_values = {0}
    for i in range(max_buttons):
        next_step_values = set()
        for button_expr in button_expressions:
            button_step_values = {button_expr(val) for val in current_step_values}
            next_step_values.update(button_step_values)

        next_step_values = {value for value in next_step_values if value < 10000}
        current_step_values = next_step_values
        result.update(next_step_values)

    return result
