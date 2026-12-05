"""Advent of Code 2025 - day 2"""

from common import get_input


# Part 1
def main1() -> str | int | None:
    input_data = get_input(2, example_data=False)
    program = list(input_data[0])
    point = "r"
    dist = 0
    for next_point in program:
        dist += _dist_to_new_waypoint(point, next_point)
        point = next_point
    return dist


def _dist_to_new_waypoint(current_point: str, new_point: str) -> int:
    dist = 0
    point = current_point
    while True:
        point = _next_waypoint(point)
        dist += 1
        if point == new_point:
            return dist


def _next_waypoint(current_point: str):
    waypoints = list("roygbv")
    current_index = waypoints.index(current_point)
    next_index = (current_index + 1) % len(waypoints)
    return waypoints[next_index]


# Part 2
def main2() -> str | int | None:
    input_data = get_input(2, example_data=False, example_num=2)
    program = list(input_data[0])
    waypoints = list("roygbv")
    distances_to_next = _get_distances_to_next(waypoints)
    point = "r"
    total_dist = 0
    while len(program) > 0:
        for maybe_next_point, dist in distances_to_next[point].items():
            if maybe_next_point in program:
                idx = program.index(maybe_next_point)
                program.pop(idx)
                point = maybe_next_point
                total_dist += dist
                break
    return total_dist


def _get_distances_to_next(waypoints: list[str]) -> dict[str, dict[str, int]]:
    distances = {}
    for point in waypoints:
        distances_from_point = {
            new_point: _dist_to_new_waypoint(point, new_point)
            for new_point in waypoints
        }
        distances_from_point_sorted = dict(
            sorted(distances_from_point.items(), key=lambda i: i[1], reverse=True)
        )
        distances[point] = distances_from_point_sorted
    return distances


if __name__ == "__main__":
    for part, main in enumerate([main1, main2], 1):
        if ans := main():
            print(f"The answer to part {part} is: {ans}")
