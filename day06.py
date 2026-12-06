"""Advent of Code 2025 - day 6"""

from common import get_input


# Part 1
def main1() -> str | int | None:
    input_data = get_input(6, example_data=False)
    connections = _get_connections(input_data)
    border_lights, corners = _get_border_lights(connections)
    grid = {}
    _add_borders(connections, grid, border_lights, corners)
    _add_internal_lights(connections, grid)
    middle_light_pos = _find_grid_middle(grid)
    return grid[middle_light_pos]


def _get_connections(input_data: list[str]) -> dict[int, set[int]]:
    connections = {}
    for line in input_data:
        light, connected_lights_str = line.split("-")
        connected_lights = connected_lights_str.split(",")
        for connected_light in connected_lights:
            _add_connection(connections, int(light), int(connected_light))
    return connections


def _add_connection(connections: dict[int, set[int]], light1: int, light2: int) -> None:
    if light1 not in connections:
        connections[light1] = set()
    if light2 not in connections:
        connections[light2] = set()
    connections[light1].add(light2)
    connections[light2].add(light1)


def _get_border_lights(
    connections: dict[int, list[int]],
) -> tuple[list[int], list[int]]:
    border_lights = []
    corners = []
    for light, connected_lights in connections.items():
        if len(connected_lights) <= 3:
            border_lights.append(light)
        if len(connected_lights) == 2:
            corners.append(light)
    return border_lights, corners


def _add_borders(
    connections: dict[int, list[int]],
    grid: dict[tuple[int], int],
    border_lights: list[int],
    corners: list[int],
    reverse_direction: bool = False,
) -> None:
    if not reverse_direction:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    else:
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    light = corners[0]
    pos = (0, 0)
    grid[pos] = light
    for _ in range(4):
        direction = directions.pop(0)
        light, pos = _add_border(
            connections, grid, border_lights, light, pos, direction
        )


def _add_border(
    connections: dict[int, list[int]],
    grid: dict[tuple[int], int],
    border_lights: list[int],
    start_light: int,
    start_pos: tuple[int],
    direction: tuple[int],
) -> tuple[int, tuple[int]]:
    pos = start_pos
    light = start_light
    while True:
        pos = (pos[0] + direction[0], pos[1] + direction[1])
        light, is_corner = _find_border_light_connected_to(
            connections, grid, border_lights, light
        )
        if light == -1:  # No new connecting light is found when we are back at start
            break
        grid[pos] = light
        if is_corner:
            break
    return light, pos


def _find_border_light_connected_to(
    connections: dict[int, list[int]],
    grid: dict[tuple[int], int],
    border_lights: list[int],
    light: int,
) -> tuple[int, bool]:
    found_light = -1
    is_corner = False
    for border_light in border_lights:
        border_light_connections = connections[border_light]
        if light in border_light_connections and border_light not in grid.values():
            if len(border_light_connections) == 2:
                is_corner = True
            found_light = border_light
            break
    return found_light, is_corner


def _add_internal_lights(
    connections: dict[int, list[int]], grid: dict[tuple[int], int]
) -> None:
    width, height = _grid_width_and_height(grid)
    for col in range(1, width - 1):
        for row in range(1, height - 1):
            light_above = grid[(col, row - 1)]
            light_to_the_left = grid[(col - 1, row)]
            grid[(col, row)] = _find_light_connected_to(
                connections, grid, light_above, light_to_the_left
            )


def _find_light_connected_to(
    connections: dict[int, list[int]],
    grid: dict[tuple[int], int],
    light1: int,
    light2: int,
) -> int:
    for light, connected_lights in connections.items():
        if light in grid.values():
            continue
        if light1 in connected_lights and light2 in connected_lights:
            return light
    return -1


def _grid_width_and_height(grid: dict[tuple[int], int]):
    max_col = 0
    max_row = 0
    for row, col in grid.keys():
        max_col = max(col, max_col)
        max_row = max(row, max_row)
    width = max_col + 1
    height = max_row + 1
    return width, height


def _find_grid_middle(grid: dict[tuple[int], int]) -> tuple[int, int]:
    width, height = _grid_width_and_height(grid)
    return int(width / 2), int(height / 2)


# Part 2
def main2() -> str | int | None:
    EXAMPLE = False
    input_data = get_input(6, example_data=EXAMPLE)
    if EXAMPLE:
        ref_points = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        goal_light = 7
    else:
        ref_points = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        goal_light = 2026
    connections = _get_connections(input_data)
    border_lights, corners = _get_border_lights(connections)
    grid_variants = _build_grid_variants(connections, border_lights, corners)
    for grid in grid_variants:
        if _is_feasible(grid, ref_points):
            dr, dc = _translation(grid, ref_points)
            break

    old_coords = _get_coords(grid, goal_light)
    new_coords = (old_coords[0] + dr, old_coords[1] + dc)
    return f"{new_coords[0]},{new_coords[1]}"


def _build_grid_variants(
    connections: dict[int, list[int]],
    border_lights: list[int],
    corner_lights: list[int],
) -> list[dict[tuple[int], int]]:
    grids = []
    count = 0
    for reverse_dir in [False, True]:
        for _ in range(4):  # Assume that each of the corners is the start corner
            count += 1
            print(f"Building grid variant {count}/8...")
            grid = {}
            _add_borders(connections, grid, border_lights, corner_lights, reverse_dir)
            _add_internal_lights(connections, grid)
            grids.append(grid)
            _last_to_first_in_list(corner_lights)
    return grids


def _last_to_first_in_list(l: list[int]) -> None:
    last = l.pop()
    l.insert(0, last)


def _is_feasible(
    grid: dict[tuple[int], int], ref_points: dict[int, tuple[int]]
) -> bool:
    dr = None
    dc = None
    for light, new_coords in ref_points.items():
        coords = _get_coords(grid, light)
        test_dr = new_coords[0] - coords[0]
        test_dc = new_coords[1] - coords[1]
        if dr == None:
            dr = test_dr
        if dc == None:
            dc = test_dc
        if test_dr != dr:
            return False
        if test_dc != dc:
            return False
    return True


def _translation(
    grid: dict[tuple[int], int], ref_points: dict[int, tuple[int]]
) -> tuple[int, int]:
    light = list(ref_points.keys())[0]
    new_coords = ref_points[light]
    coords = _get_coords(grid, light)
    dr = new_coords[0] - coords[0]
    dc = new_coords[1] - coords[1]
    return dr, dc


def _get_coords(grid: dict[tuple[int], int], light: int) -> tuple[int]:
    for coords, grid_light in grid.items():
        if grid_light == light:
            return coords
    return (-1, -1)


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
