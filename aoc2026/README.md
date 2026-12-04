# Advent of Code 2026

## About

My Python solutions for [Advent of Code 2026](https://adventofcode.com/2026).

## Usage

From `aoc2026/`, run `uv sync` to install the project and its development
tools with Python 3.15. Use `-d` to select the day and `-p` to select the part.

```shell
uv run alicipy-aoc2026 -d 1 -p 2
```

This example reads `data/input_01` from the current working directory and prints
the result of part 2. Add your personal puzzle inputs to `data/` as `input_01`,
`input_02`, and so on. Git ignores these files.

## Project layout

```text
src/
  aoc2026/
    __init__.py
    main.py         # CLI entry point and input reading
    day01/
      __init__.py
      main.py       # implements part_1() and part_2()
tests/
  test_day01.py     # Day 1 example tests
data/
  input_01          # local input for day 1
```

## Development

Copy the `day01` package to `day02` when starting the next day. Use
`uv run pytest tests/test_day01.py` to check the Day 1 example, and follow the
same pattern for later days.

Run the full test suite and code checks with these commands.

```sh
uv run pytest
uv run ruff check
uv run ruff format --check
uv run pyrefly check
```

Use `uv run ruff format` to apply formatting.

### Pre-commit hooks

After syncing dependencies, install the Git hook from `aoc2026/`.

```sh
uv run prek install --hook-type pre-commit
```

Commits that touch 2026 source files, tests, or tooling configuration run Ruff,
Pyrefly, and pytest. To run the hooks against all tracked 2026 files, use
`uv run prek run --all-files` from `aoc2026/`.
