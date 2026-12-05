"""Advent of Code 2025 - day 3"""

from common import get_input


# Part 1
def main1() -> str | int | None:
    input_data = get_input(3, example_data=False)
    grid, grid_size = _get_square_map(input_data)
    num_squares = 0
    for row in range(grid_size):
        for col in range(grid_size):
            num_squares += _num_squares(row, col, grid)
    return num_squares


def _get_square_map(input_data: list[str]) -> tuple[list[list[str]], int]:
    grid = [list(line) for line in input_data]
    width = len(grid)
    height = len(grid[0])
    assert width == height, "The input map is not a square, which it's assumed to be"
    return grid, width


def _num_squares(row: int, col: int, grid: list[list[str]]):
    square_count = 0
    if grid[row][col] != "#":
        return 0
    grid_size = len(grid)
    for row2 in range(row + 1, grid_size):
        if grid[row2][col] == "#":
            square_size = row2 - row
            col2 = col + square_size
            if col2 >= grid_size:
                continue
            if grid[row][col2] == "#" and grid[row2][col2] == "#":
                square_count += 1
    return square_count


# Part 2
def main2() -> str | int | None:
    input_data = get_input(3, example_data=False, example_num=2)
    grid, grid_size = _get_square_map(input_data)
    num_squares = 0
    for row in range(grid_size):
        for col in range(grid_size):
            num_squares += _num_squares2(row, col, grid)
    return num_squares


def _num_squares2(row: int, col: int, grid: list[list[str]]):
    square_count = 0
    if grid[row][col] != "#":
        return 0
    grid_size = len(grid)
    for row2 in range(row + 1, grid_size):
        for col2 in range(col, grid_size):
            if _is_square(row, col, row2, col2, grid):
                square_count += 1
    return square_count


def _is_square(row: int, col: int, row2: int, col2: int, grid: list[list[str]]) -> bool:
    if grid[row2][col2] != "#":
        return False
    dr = row2 - row
    dc = col2 - col
    corner3 = (row + dc, col - dr)
    corner4 = (row2 + dc, col2 - dr)
    if _tree_in_corner(corner3, grid) and _tree_in_corner(corner4, grid):
        return True
    return False


def _tree_in_corner(corner: tuple[int, int], grid: list[list[str]]) -> bool:
    grid_size = len(grid)
    row, col = corner
    if row < 0 or row >= grid_size or col < 0 or col >= grid_size:
        return False
    if grid[row][col] == "#":
        return True


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
