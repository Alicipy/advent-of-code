import argparse
from importlib import import_module
from pathlib import Path


def read_input_for_day(day: int) -> list[str]:
    path = Path("data") / f"input_{day:02d}"
    return path.read_text(encoding="utf-8").splitlines()


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run Advent of Code 2026 solutions.")
    parser.add_argument("-d", "--day", type=int, required=True, help="Day number")
    parser.add_argument("-p", "--part", type=int, choices=(1, 2), required=True)
    args = parser.parse_args(argv)
    if args.day < 1:
        parser.error("day must be positive")

    day_package = f"aoc2026.day{args.day:02d}"
    module_name = f"{day_package}.main"
    try:
        module = import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name not in (day_package, module_name):
            raise
        parser.error(f"day {args.day:02d} has no solution module")

    solve = getattr(module, f"part_{args.part}", None)
    if solve is None:
        parser.error(f"day {args.day:02d} has no part_{args.part} function")

    try:
        lines = read_input_for_day(args.day)
    except FileNotFoundError:
        parser.error(f"missing input file data/input_{args.day:02d}")

    print(f"Result: {solve(lines)}")
