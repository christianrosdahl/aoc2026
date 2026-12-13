"""Advent of Code 2025 - day 7"""

from common import get_input
import numpy as np

Params = list[str | tuple[int, int]]
Instruction = tuple[str, Params]


# Part 1
def main1() -> str | int | None:
    input_data = get_input(7, example_data=False)
    instructions = _parse_input(input_data)
    cache = {}
    coords = _eval(instructions, cache, "SHOVEL")
    return ",".join([str(coord) for coord in coords])


def _parse_input(input_data: list[str]) -> dict[str, Instruction]:
    locations = {}
    for line in input_data:
        parts = line.split()
        loc = parts[0]
        if "at" in line:
            coords = _to_tuple(parts[-1])
            locations[loc] = ("at", [coords])
        elif "from" in line:
            coords = _to_tuple(parts[2])
            ref_loc = parts[-1]
            locations[loc] = ("from", [coords, ref_loc])
        elif "between" in line:
            loc1 = parts[3]
            loc2 = parts[5]
            locations[loc] = ("between", [loc1, loc2])
        else:
            raise ValueError(f"Invalid input line: {line}")
    return locations


def _to_tuple(coord_str: str) -> tuple[int]:
    return tuple([int(i) for i in coord_str.split(",")])


def _eval(
    instructions: dict[str, Instruction],
    cache: dict[str, tuple[int, int]],
    loc: str,
) -> tuple[int, int]:
    description_type, params = instructions[loc]
    if loc in cache:
        return cache[loc]

    match description_type:
        case "at":
            result = params[0]
            cache[loc] = result
            return result
        case "from":
            diff, ref_loc_name = params
            ref_loc = _eval(instructions, cache, ref_loc_name)
            result = (ref_loc[0] + diff[0], ref_loc[1] + diff[1])
            cache[loc] = result
            return result
        case "between":
            loc1_name, loc2_name = params
            loc1 = _eval(instructions, cache, loc1_name)
            loc2 = _eval(instructions, cache, loc2_name)
            result = (int((loc1[0] + loc2[0]) / 2), int((loc1[1] + loc2[1]) / 2))
            cache[loc] = result
            return result


# Part 2 - Attempt 2: The method works for finding e.g. 'SHOVEL', but the coordinates
# for 'X' are not integers. It's probably hard to solve it numerically due to that
# it's a large system of equations with large variation in the b-vector values.
def main2() -> str | int | None:
    input_data = get_input(7, example_data=False)
    instructions, variables = _parse_input2(input_data)
    A_x, b_x = _get_matrices(instructions, variables, 0)
    A_y, b_y = _get_matrices(instructions, variables, 1)
    x_coords = np.linalg.pinv(A_x) @ b_x
    y_coords = np.linalg.pinv(A_y) @ b_y
    locations = {}
    for i, (x, y) in enumerate(zip(x_coords, y_coords)):
        locations[variables[i]] = (x, y)
    coords = locations["X"]
    print("NOTE: Incorrect solution for part 2 (read comment above main function)!")
    return ",".join([str(int(round(coord))) for coord in coords])


def _parse_input2(input_data: list[str]) -> tuple[dict[str, Instruction], list[str]]:
    variables = set()
    locations = {}
    for line in input_data:
        parts = line.split()
        loc = parts[0]
        variables.add(loc)
        if "at" in line:
            coords = _to_tuple(parts[-1])
            locations[loc] = ("at", [coords])
        elif "from" in line:
            coords = _to_tuple(parts[2])
            ref_loc = parts[-1]
            variables.add(ref_loc)
            locations[loc] = ("from", [coords, ref_loc])
        elif "between" in line:
            loc1 = parts[3]
            loc2 = parts[5]
            variables.add(loc1)
            variables.add(loc2)
            locations[loc] = ("between", [loc1, loc2])
        else:
            raise ValueError(f"Invalid input line: {line}")
    return locations, list(variables)


def _get_matrices(
    instructions: dict[str, Instruction], variables: list[str], dim: int
) -> tuple[np.array, np.array]:
    rows = len(instructions)
    cols = len(variables)
    A = np.zeros((rows, cols), dtype=int)
    b = np.zeros(rows, dtype=int)
    for instruction_num, (loc, (instruction_type, params)) in enumerate(
        instructions.items()
    ):
        loc_idx = variables.index(loc)
        match instruction_type:
            case "at":
                A[instruction_num, loc_idx] = 1
                b[instruction_num] = params[0][dim]
            case "from":
                coords = params[0]
                ref_idx = variables.index(params[1])
                A[instruction_num, loc_idx] = 1
                A[instruction_num, ref_idx] = -1
                b[instruction_num] = coords[dim]
            case "between":
                loc1_idx = variables.index(params[0])
                loc2_idx = variables.index(params[1])
                A[instruction_num, loc_idx] = 2
                A[instruction_num, loc1_idx] = -1
                A[instruction_num, loc2_idx] = -1
    return A, b


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
