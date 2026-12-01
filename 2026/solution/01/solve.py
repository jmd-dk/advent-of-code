import collections
import math
import sys


def read(stream=sys.stdin):
    return [int(line) for line in stream]


def solve_one(nums):
    return math.prod(num for num, _ in collections.Counter(nums).most_common(3))


def solve_two(nums):
    return math.prod(num for num, _ in collections.Counter(nums).most_common()[:-4:-1])


if __name__ == "__main__":
    input_data = read()
    print(solve_one(input_data))
    print(solve_two(input_data))
