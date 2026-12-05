"""Advent of Code 2025 - day 1"""

from common import get_input


# Part 1
def main1() -> str | int | None:
    input_data = get_input(1, example_data=False)
    numbers = [int(i) for i in input_data]
    numbers_by_frequency = _get_number_frequencies(numbers, reverse=True)
    most_frequent_numbers = list(numbers_by_frequency.keys())[:3]
    return _multiply(most_frequent_numbers)


def _get_number_frequencies(number_list: list[int], reverse=False) -> dict[int, int]:
    number_frequencies = {}
    for num in number_list:
        counts = number_frequencies.setdefault(num, 0)
        number_frequencies[num] = counts + 1
    return _sort_dict_by_value(number_frequencies, reverse)


def _sort_dict_by_value(d: dict, reverse=False) -> dict:
    return dict(sorted(d.items(), key=lambda item: item[1], reverse=reverse))


def _multiply(numbers: list[int]) -> int:
    product = 1
    for num in numbers:
        product *= num
    return product


# Part 2
def main2() -> str | int | None:
    input_data = get_input(1, example_data=False)
    numbers = [int(i) for i in input_data]
    numbers_by_frequency = _get_number_frequencies(numbers, reverse=False)
    least_frequent_numbers = list(numbers_by_frequency.keys())[:3]
    return _multiply(least_frequent_numbers)


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
