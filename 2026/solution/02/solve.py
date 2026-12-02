import collections
import itertools
import sys


def read(stream=sys.stdin):
    return stream.read().rstrip()


def solve_one(program):
    waypoints = itertools.cycle("roygbv")
    next(waypoints)  # get robot into initial position
    dist = 0
    for target in program:
        for waypoint in waypoints:
            dist += 1
            if waypoint == target:
                break
    return dist


def solve_two(program):
    waypoints_spec = "roygbv"
    waypoints = itertools.cycle(waypoints_spec)
    next(waypoints)  # get robot into initial position

    def move(waypoints, target):
        dist = 0
        for waypoint in waypoints:
            dist += 1
            if waypoint == target:
                break
        return dist

    def check_distance(target):
        nonlocal waypoints
        waypoints, waypoints_cp = itertools.tee(waypoints)
        return move(waypoints_cp, target)

    dist = 0
    instructions = collections.Counter(program)
    while instructions:
        target = max(instructions, key=check_distance)
        dist += move(waypoints, target)
        dist += len(waypoints_spec) * (instructions[target] - 1)
        instructions.pop(target)
    return dist


if __name__ == "__main__":
    input_data = read()
    print(solve_one(input_data))
    print(solve_two(input_data))
