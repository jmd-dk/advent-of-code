import collections
import itertools
import sys


def read(stream=sys.stdin):
    connected_lights = collections.defaultdict(set)
    for line in stream:
        lhs, rhs = line.split("-")
        light_a = int(lhs)
        for light_b in map(int, rhs.split(",")):
            connected_lights[light_a].add(light_b)
            connected_lights[light_b].add(light_a)
    return connected_lights


def solve_one(connected_lights):
    shell_prev = set()
    shell = {light for light, connected in connected_lights.items() if len(connected) < 4}
    while len(shell) != 1:
        shell_next = {
            neighbor for light in shell for neighbor in connected_lights[light]
        }.difference(shell, shell_prev)
        shell_prev, shell = shell, shell_next
    return shell.pop()


def solve_two(connected_lights):
    coordinate_targets = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }
    light_target = 2026

    # Pick first corner (arbitrary)
    corner = next(light for light, connected in connected_lights.items() if len(connected) == 2)

    # Pick first edge (arbitrary direction from first corner)
    edge = [corner, next(iter(connected_lights[corner]))]
    while len(connected_lights[edge[-1]]) != 2:
        for neighbor in connected_lights[edge[-1]]:
            if neighbor != edge[-2] and len(connected_lights[neighbor]) < 4:
                edge.append(neighbor)
                break

    # Build coordinate mapping row by row
    row = edge
    coordinates = {}
    i = 0
    while row:
        coordinates |= {light: (i, j) for j, light in enumerate(row)}
        i += 1
        row = [
            neighbor
            for light in row
            for neighbor in connected_lights[light]
            if neighbor not in coordinates
        ]

    # Match targets against all possible orientations of the grid
    def get_orientation(coordinate_targets):
        for swap, sign_i, sign_j in itertools.product((False, True), (+1, -1), (+1, -1)):

            def get_transformed_coordinates(offset=(0, 0)):
                def transform(i, j):
                    if swap:
                        i, j = j, i
                    return sign_i * i + offset[0], sign_j * j + offset[1]

                return {light: transform(i, j) for light, (i, j) in coordinates.items()}

            coordinates_transformed = get_transformed_coordinates()
            offsets = {
                tuple(ct - c for ct, c in zip(coordinate_target, coordinates_transformed[light]))
                for light, coordinate_target in coordinate_targets.items()
            }
            if len(offsets) == 1:
                offset = offsets.pop()
                coordinates_transformed = get_transformed_coordinates(offset)
                return coordinates_transformed

    coordinates_transformed = get_orientation(coordinate_targets)
    return ",".join(map(str, coordinates_transformed[light_target]))


if __name__ == "__main__":
    input_data = read()
    print(solve_one(input_data))
    print(solve_two(input_data))
