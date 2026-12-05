"""Advent of Code 2025 - day 4"""

from common import get_input


# Part 1
def main1() -> str | int | None:
    input_data = get_input(4, example_data=False)
    ans = 0
    for bar_code in input_data:
        ans += _min_instruction_len(bar_code)
    return ans


def _min_instruction_len(bar_code: str):
    for instruction_len in range(1, len(bar_code)):
        if _instruction_len_possible(instruction_len, bar_code):
            return instruction_len
    return len(bar_code)


def _instruction_len_possible(instruction_len: int, bar_code: str) -> bool:
    padded_bar_code = _pad_string_to_be_divisible_by(bar_code, instruction_len)
    num_parts = int(len(padded_bar_code) / instruction_len)
    reference_part = padded_bar_code[:instruction_len]
    for comparison_part_number in range(1, num_parts):
        start_idx = comparison_part_number * instruction_len
        end_idx = (comparison_part_number + 1) * instruction_len
        comparison_part = padded_bar_code[start_idx:end_idx]
        if not _parts_matching(reference_part, comparison_part):
            return False
        else:
            reference_part = _update_reference_part(reference_part, comparison_part)
    return True


def _pad_string_to_be_divisible_by(string: str, divisor: int) -> None:
    rest = len(string) % divisor
    padding_number = divisor - rest if rest > 0 else 0
    return string + "?" * padding_number


def _parts_matching(string1: str, string2: str) -> bool:
    if len(string1) != len(string2):
        return False
    for i in range(len(string1)):
        char1 = string1[i]
        char2 = string2[i]
        if char1 != char2 and char1 != "?" and char2 != "?":
            return False
    return True


def _update_reference_part(reference_part: str, comparison_part: str) -> bool:
    new_reference_part = ""
    for i in range(len(reference_part)):
        ref_char = reference_part[i]
        comparison_char = comparison_part[i]
        if ref_char == "?" and comparison_char != "?":
            new_reference_part += comparison_char
        else:
            new_reference_part += ref_char
    return new_reference_part


# Part 2
def main2() -> str | int | None:
    input_data = get_input(4, example_data=False, example_num=2)
    bar_code = "".join(input_data)
    return _min_instruction_len(bar_code)


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
