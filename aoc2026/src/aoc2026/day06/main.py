import itertools
import math

type Grid = list[list[int]]
type Connections = list[list[int]]
type Position = tuple[int, int]
type Distance = tuple[int, int]


POS_1 = (47, 30)
POS_2 = (29, 59)
POS_3 = (56, 35)

_SEARCHED_IDX = 2026

POSS = (POS_1, POS_2, POS_3)


def part_1(lines: list[str]) -> int | str:
    valid_fillings = _solve_common(lines)
    assert valid_fillings

    valid_filling = valid_fillings[0]

    m = len(valid_filling) // 2

    return valid_filling[m][m] + 1


def part_2(lines: list[str], pos=POSS, idx=_SEARCHED_IDX) -> int | str:
    fillings = _solve_common(lines)

    p1, p2, p3 = pos

    expected_diff_2_1 = _sub_pos(p1, p2)
    expected_diff_3_1 = _sub_pos(p1, p3)

    for filling in fillings:
        id1 = _get_pos_for_id(filling, 0)
        id2 = _get_pos_for_id(filling, 1)
        id3 = _get_pos_for_id(filling, 2)

        diff_2_1 = _sub_pos(id1, id2)
        diff_3_1 = _sub_pos(id1, id3)

        if expected_diff_2_1 == diff_2_1 and expected_diff_3_1 == diff_3_1:
            indexed_pos = _get_pos_for_id(filling, idx - 1)
            difference = _sub_pos(id1, indexed_pos)
            solution = p1[0] + difference[0], p1[1] + difference[1]
            return f"{solution[0]},{solution[1]}"

    raise RuntimeError("Expected to find a solution")


def _solve_common(lines: list[str]) -> list[Grid]:
    connection_tuples = [con for line in lines for con in _parse_line_to_connections(line)]
    max_id = max([max(con[0], con[1]) for con in connection_tuples])

    connections = [[] for _ in range(max_id)]
    for con_tuple in connection_tuples:
        l1, l2 = con_tuple
        connections[l1 - 1].append(l2 - 1)
        connections[l2 - 1].append(l1 - 1)

    corner_distances = _distance_from_corners(connections)
    max(range(len(corner_distances)), key=lambda i: corner_distances[i])

    fillings = _generate_all_fillings(corner_distances, connections)
    return fillings


def _sub_pos(id_a: Position, id_b: Position) -> Distance:
    return id_b[0] - id_a[0], id_b[1] - id_a[1]


def _parse_line_to_connections(line: str) -> list[tuple[int, int]]:
    result = []
    fr, to_list = line.split("-")
    for to in to_list.split(","):
        con = (int(fr), int(to))
        result.append(con)

    return result


def _distance_from_corners(connections) -> list[int]:

    def _bfs(filled_values: list[int], current_points: set[int], distance: int) -> None:
        if not current_points:
            return

        new_points = set()

        for point in current_points:
            assert filled_values[point] == -1
            filled_values[point] = distance

            neighbours = connections[point]
            for neighbour in neighbours:
                if filled_values[neighbour] == -1:
                    new_points.add(neighbour)

        _bfs(filled_values, new_points, distance + 1)

    corners = _detect_corners(connections)
    filled_values = [-1 for con in connections]

    _bfs(filled_values, corners, 0)

    return filled_values


def _detect_corners(connections: Connections) -> set[int]:

    result = set()
    for fr, tos in enumerate(connections):
        if len(tos) == 2:
            result.add(fr)

    return result


def _generate_all_fillings(
    corner_distances: list[int], connections: Connections
) -> list[list[list[int]]]:
    square_size = math.isqrt(sum(bool(c) for c in connections))
    middle_entry = max(range(len(corner_distances)), key=lambda i: corner_distances[i])
    direct_neighbours = sorted(connections[middle_entry])

    grids = []

    for perm in itertools.permutations(direct_neighbours):
        grid = [[-1] * square_size for _ in range(square_size)]
        m = square_size // 2
        grid[m][m] = middle_entry
        grid[m - 1][m], grid[m + 1][m], grid[m][m - 1], grid[m][m + 1] = perm

        successful = _generate_filling(grid, connections)
        if successful:
            grids.append(grid)

        sum(v == -1 for row in grid for v in row)

    return grids


def _generate_filling(grid: Grid, conns: Connections) -> bool:

    square_size = len(grid)
    free_numbers = {i for i, c in enumerate(conns) if c}
    m = square_size // 2
    free_numbers -= {grid[m][m], grid[m - 1][m], grid[m + 1][m], grid[m][m - 1], grid[m][m + 1]}
    while True:
        prev = len(free_numbers)
        for x, row in enumerate(grid):
            for y, num in enumerate(row):
                if num == -1:
                    neighbour_values = _get_neighbour_values(grid, (x, y))
                    filled_neighbour_values = neighbour_values - {-1}
                    if not filled_neighbour_values:
                        continue

                    allowed_values = _construct_valid_values(
                        free_numbers, conns, filled_neighbour_values
                    )

                    if not allowed_values:
                        return False

                    if len(allowed_values) == 1:
                        value = allowed_values.pop()
                        grid[x][y] = value
                        free_numbers -= {value}

        if not free_numbers:
            return True

        if len(free_numbers) == prev:
            return False


def _get_neighbour_values(grid: Grid, pos: Position) -> set[int]:
    neighbours = set()
    x, y = pos
    if x - 1 >= 0:
        neighbours.add(grid[x - 1][y])
    if y - 1 >= 0:
        neighbours.add(grid[x][y - 1])
    if x + 1 < len(grid):
        neighbours.add(grid[x + 1][y])
    if y + 1 < len(grid):
        neighbours.add(grid[x][y + 1])

    return neighbours


def _construct_valid_values(
    free_numbers: set[int], conns: Connections, filled_neighbour_values: set[int]
) -> set[int]:
    return free_numbers.intersection(*(set(conns[n]) for n in filled_neighbour_values))


def _get_pos_for_id(grid: Grid, value: int) -> Position:
    for x, row in enumerate(grid):
        for y, c in enumerate(row):
            if c == value:
                return x, y

    raise RuntimeError(f"Expected to find a the entry {value}")
