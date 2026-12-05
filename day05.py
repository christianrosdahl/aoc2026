"""Advent of Code 2025 - day 5"""

from common import get_input


# Part 1
def main1() -> str | int | None:
    input_data = get_input(5, example_data=False)[0]
    buttons = _parse_data(input_data)
    max_num_presses = 3
    reachable_numbers = set()
    cache = {}
    combos = _button_combinations(len(buttons), max_num_presses)
    for combo in combos:
        result = _eval_combo(cache, buttons, combo)
        reachable_numbers.add(result)
    return _set_sum(reachable_numbers)


def _combine(sequence_starts: list[list[int]], num_buttons: int) -> list[list[int]]:
    combos = []
    for sequence_start in sequence_starts:
        for last_button in range(num_buttons):
            combos.append(sequence_start + [last_button])
    return combos


def _parse_data(input_data: str) -> list[dict[str, str | int]]:
    buttons = []
    for button_description in input_data.split(" "):
        buttons.append(
            {
                "type": _get_button_type(button_description),
                "args": _get_button_args(button_description),
            }
        )
    return buttons


def _get_button_type(button_description: str) -> str:
    for button_type in ["*", "/", "->", "oct", "bksp"]:
        if button_type in button_description:
            return button_type
    return "append"


def _get_button_args(button_description: str) -> list[int]:
    return [int(char) for char in button_description if char.isdigit()]


def _press_button(button: dict[str, str | int], input: int) -> int:
    args = button["args"]
    match button["type"]:
        case "append":
            return int(str(input) + str(args[0])) if input != 0 else args[0]
        case "*":
            return input * args[0]
        case "/":
            return input // args[0]
        case "->":
            return int(str(input).replace(str(args[0]), str(args[1])))
        case "oct":
            return int(oct(input)[2:])
        case "bksp":
            return int(str(input)[:-1]) if len(str(input)) > 1 else 0


def _button_combinations(num_buttons: int, max_num_presses: int) -> list[tuple[int]]:
    combos = [[]]
    for num_presses in range(1, max_num_presses + 1):
        combos_with_one_press_to_little = [
            combo for combo in combos if len(combo) == num_presses - 1
        ]
        new_combos = _combine(combos_with_one_press_to_little, num_buttons)
        combos += new_combos
    return [tuple(combo) for combo in combos]


def _eval_combo(
    cache: dict[tuple[int], int], buttons: list[dict[str, str | int]], combo: tuple[int]
) -> int:
    if combo in cache:
        return cache[combo]
    elif len(combo) == 0:
        return 0
    result = 0
    if len(combo) > 1:
        result = cache[combo[:-1]]
    result = _press_button(buttons[combo[-1]], result)
    cache[combo] = result
    return result


def _set_sum(s: set[int]) -> int:
    sum = 0
    for i in list(s):
        sum += i
    return sum


# Part 2
def main2() -> str | int | None:
    DIGIT_LIMIT = 4
    input_data = get_input(5, example_data=False)[0]
    buttons = _parse_data(input_data)
    reachable_numbers = {0}  # 0 is reached with 0 presses
    cache = {}
    combos = [[]]
    while True:
        new_combos = _button_combinations_with_one_more_press(len(buttons), combos)
        new_relevant_combos = []
        for combo in new_combos:
            result = _eval_combo(cache, buttons, combo)
            if result not in reachable_numbers and len(str(result)) <= DIGIT_LIMIT:
                new_relevant_combos.append(combo)
                reachable_numbers.add(result)
        if len(new_relevant_combos) == 0:
            break
        combos = new_relevant_combos
    return _set_sum(reachable_numbers)


def _button_combinations_with_one_more_press(
    num_buttons: int, sequence_starts: list[tuple[int]]
) -> list[tuple[int]]:
    sequence_starts = [list(sequence_start) for sequence_start in sequence_starts]
    new_combos = _combine(sequence_starts, num_buttons)
    return [tuple(combo) for combo in new_combos]


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
