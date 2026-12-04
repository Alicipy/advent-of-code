import itertools


def part_1(lines: list[str]) -> int | str:
    trees = _extract_trees(lines)
    result = _find_squares(trees, True)
    return result


def part_2(lines: list[str]) -> int | str:
    trees = _extract_trees(lines)
    result = _find_squares(trees, False)
    return result


def _extract_trees(plan: list[str]) -> set[tuple[int, int]]:
    trees = set()
    for x, line in enumerate(plan):
        for y, char in enumerate(line):
            if char == "#":
                trees.add((x, y))
    return trees


def _find_squares(trees: set[tuple[int, int]], must_align: bool) -> int:
    result = 0
    for base_tree, other_tree in itertools.combinations(sorted(trees), 2):
        dx = other_tree[0] - base_tree[0]
        dy = other_tree[1] - base_tree[1]
        vector = (dx, dy)

        if must_align and (dx != 0 and dy != 0):
            continue

        if _check_square(base_tree, vector, trees):
            result += 1
    return result // 2


def _check_square(
    base_tree: tuple[int, int], vector: tuple[int, int], trees: set[tuple[int, int]]
) -> bool:

    assert base_tree in trees
    known_tree = (base_tree[0] + vector[0], base_tree[1] + vector[1])
    assert known_tree in trees

    potential_tree_1 = (base_tree[0] + vector[1], base_tree[1] - vector[0])
    potential_tree_2 = (potential_tree_1[0] + vector[0], potential_tree_1[1] + vector[1])

    return potential_tree_1 in trees and potential_tree_2 in trees
