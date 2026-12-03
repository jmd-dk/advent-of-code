import itertools
import sys


def read(stream=sys.stdin):
    return {
        (i, j) for i, line in enumerate(stream) for j, c in enumerate(line) if c == "#"
    }


def solve_one(corners):
    num_squares = 0
    for nw, ne in itertools.permutations(corners, 2):
        length = ne[1] - nw[1]
        if length <= 0 or nw[0] != ne[0]:  # check order and alignment
            continue
        sw = (nw[0] + length, nw[1])
        se = (sw[0], ne[1])
        num_squares += sw in corners and se in corners
    return num_squares


def solve_two(corners):
    num_squares = 0
    for nw, ne in itertools.permutations(corners, 2):
        hight = ne[0] - nw[0]
        width = ne[1] - nw[1]
        if hight <= 0 or width < 0:  # check order and account for alignment
            continue
        sw = (nw[0] + width, nw[1] - hight)
        se = (ne[0] + width, ne[1] - hight)
        num_squares += sw in corners and se in corners
    return num_squares


if __name__ == "__main__":
    input_data = read()
    print(solve_one(input_data))
    print(solve_two(input_data))
