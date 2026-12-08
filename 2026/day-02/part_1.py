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


def find_distance(program: str) -> int:
    distance = 0
    curr_pos = Color.r  # robot always start at r

    for waypoint in program:
        target_pos = Color[waypoint]
        curr_distance = (target_pos - curr_pos) % 6
        if curr_distance == 0:
            curr_distance = 6

        distance += curr_distance
        curr_pos = target_pos  # update where robot is now

    return distance


if __name__ == "__main__":
    main()
