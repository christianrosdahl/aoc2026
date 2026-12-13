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


# Part 2 - Attempt 1
# Problem: Method doesn't work. After 8 iterations, the number of known locations is
# stabilized at 200, and 'X' has not been found at this point.
def main2() -> str | int | None:
    input_data = get_input(7, example_data=False)
    original_instructions = _parse_input(input_data)
    instructions = {}
    for location, instruction in original_instructions.items():
        _add_instruction(instructions, location, instruction)
    _add_inverse_instructions(instructions, original_instructions)

    known = {}
    iter_count = 0
    max_iter = 100
    x_found = False
    while not x_found:
        iter_count += 1
        _update_known(instructions, known)
        x_found = "X" in known
        x_found_str = "X is found!" if x_found else "X NOT found..."
        print(f"Iteration {iter_count}: {len(known)} known locations, {x_found_str}")
        if iter_count >= max_iter:
            break
    if x_found:
        return known["X"]


def _add_instruction(
    instructions: dict[str, list[Instruction]],
    location: str,
    instruction: Instruction,
) -> None:
    if location in instructions:
        instructions[location].append(instruction)
    else:
        instructions[location] = [instruction]


def _add_inverse_instructions(
    instructions: dict[str, list[Instruction]],
    original_instructions: dict[str, Instruction],
) -> None:
    for location, (description_type, params) in original_instructions.items():
        match description_type:
            case "from":
                coords = params[0]
                ref_loc = params[1]
                _add_instruction(
                    instructions,
                    ref_loc,
                    ("from", [(-coords[0], -coords[1]), location]),
                )
            case "between":
                loc1 = params[0]
                loc2 = params[1]
                _add_instruction(instructions, loc1, ("2a-b", [location, loc2]))
                _add_instruction(instructions, loc2, ("2a-b", [location, loc1]))


def _update_known(
    instructions_dict: dict[str, Instruction], known: dict[str, tuple[int, int]]
) -> int:
    new_instructions = []
    for loc, instructions in instructions_dict.items():
        if loc in known:
            continue
        for instruction in instructions:
            description_type, params = instruction
            match description_type:
                case "at":
                    result = params[0]
                    known[loc] = result
                case "from":
                    diff, ref_loc_name = params
                    if ref_loc_name in known:
                        ref_loc = known[ref_loc_name]
                        result = (ref_loc[0] + diff[0], ref_loc[1] + diff[1])
                        known[loc] = result
                case "between":
                    loc1_name, loc2_name = params
                    if loc1_name in known and loc2_name in known:
                        loc1 = known[loc1_name]
                        loc2 = known[loc2_name]
                        result = (
                            int((loc1[0] + loc2[0]) / 2),
                            int((loc1[1] + loc2[1]) / 2),
                        )
                        known[loc] = result
                    if loc1_name in known:
                        loc1 = known[loc1_name]
                        new_instructions.append([loc, ("from/2", [loc1, loc2_name])])
                    if loc2_name in known:
                        loc2 = known[loc2_name]
                        new_instructions.append([loc, ("from/2", [loc2, loc1_name])])
                case "2a-b":
                    loc1_name, loc2_name = params
                    if loc1_name in known and loc2_name in known:
                        loc1 = known[loc1_name]
                        loc2 = known[loc2_name]
                        result = (2 * loc1[0] - loc2[0], 2 * loc1[1] - loc2[1])
                        known[loc] = result
                    if loc1_name is known:
                        loc1 = known[loc1_name]
                        diff = (2 * loc1[0], 2 * loc1[1])
                        new_instructions.append([loc, ("from-", [diff, loc2_name])])
                    if loc2_name is known:
                        loc2 = known[loc2_name]
                        diff = (-loc2[0], -loc2[1])
                        new_instructions.append([loc, ("from*2", [diff, loc1_name])])
                case "from/2":
                    diff, ref_loc_name = params
                    if ref_loc_name in known:
                        ref_loc = known[ref_loc_name]
                        result = (
                            int((ref_loc[0] + diff[0]) / 2),
                            int((ref_loc[1] + diff[1]) / 2),
                        )
                        known[loc] = result
                case "from-":
                    diff, ref_loc_name = params
                    if ref_loc_name in known:
                        ref_loc = known[ref_loc_name]
                        result = (ref_loc[0] - diff[0], ref_loc[1] - diff[1])
                        known[loc] = result
                case "from*2":
                    diff, ref_loc_name = params
                    if ref_loc_name in known:
                        ref_loc = known[ref_loc_name]
                        result = (2 * ref_loc[0] + diff[0], 2 * ref_loc[1] + diff[1])
                        known[loc] = result

    for loc, new_instruction in new_instructions:
        _add_instruction(instructions_dict, loc, new_instruction)


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
