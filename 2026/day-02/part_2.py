from collections import Counter
from enum import IntEnum


class Color(IntEnum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


def main() -> None:
    with open("input.txt", "r", encoding="utf-8") as f:
        data = "\n".join(line.strip() for line in f)

    robot_distance = find_distance(data)
    print(robot_distance)
    rearranged = rearrange_program_for_max_distance(data)
    print(rearranged)


def step_distance(curr: Color, target: Color) -> int:
    dist = (target - curr) % 6
    return 6 if dist == 0 else dist


def find_distance(program: str) -> int:
    max_distance_program = rearrange_program_for_max_distance(program)
    distance = 0
    curr_pos = Color.r  # robot always start at r

    for waypoint in max_distance_program:
        target_pos = Color[waypoint]
        distance += step_distance(curr_pos, target_pos)
        curr_pos = target_pos  # update where robot is now

    return distance


def rearrange_program_for_max_distance(program: str) -> str:
    count = Counter(program)
    curr = Color.r  # robot always starts at r
    res = []

    while count:
        next_color = max(count.keys(), key=lambda c: step_distance(curr, Color[c]))
        res.append(next_color * count.pop(next_color))
        curr = Color[next_color]

    return "".join(res)


if __name__ == "__main__":
    main()
