"""Advent of Code 2025 - day 7"""

from common import get_input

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
            if ref_loc_name == "X":
                print("A")
            ref_loc = _eval(instructions, cache, ref_loc_name)
            result = (ref_loc[0] + diff[0], ref_loc[1] + diff[1])
            cache[loc] = result
            return result
        case "between":
            loc1_name, loc2_name = params
            if loc1_name == "X" or loc2_name == "X":
                print("B")
            loc1 = _eval(instructions, cache, loc1_name)
            loc2 = _eval(instructions, cache, loc2_name)
            result = (int((loc1[0] + loc2[0]) / 2), int((loc1[1] + loc2[1]) / 2))
            cache[loc] = result
            return result


# Part 2
def main2() -> str | int | None:
    input_data = get_input(7, example_data=False)


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
