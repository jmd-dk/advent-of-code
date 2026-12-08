import collections
import dataclasses
import fractions
import re
import sys


@dataclasses.dataclass
class Absolute:
    name: str
    x: int
    y: int


@dataclasses.dataclass
class Relative:
    name: str
    other: str
    dx: int
    dy: int


@dataclasses.dataclass
class Between:
    name: str
    first: str
    second: str


def read(stream=sys.stdin):
    pattern = re.compile(
        r"(?P<name>\w+) is (?:"
        r"(?P<absolute>at (?P<x>[^,]+),(?P<y>\S+))"
        r"|(?P<relative>(?P<dx>[^,]+),(?P<dy>\S+) from (?P<other>\w+))"
        r"|(?P<between>between (?P<first>\w+) and (?P<second>\w+))"
        r")"
    )

    def parse(m):
        name = m["name"]
        match m.lastgroup:
            case "absolute":
                return Absolute(name, int(m["x"]), int(m["y"]))
            case "relative":
                return Relative(name, m["other"], int(m["dx"]), int(m["dy"]))
            case "between":
                return Between(name, m["first"], m["second"])

    instructions = collections.defaultdict(list)
    for line in stream:
        instructions[(instruction := parse(pattern.match(line))).name].append(instruction)

    return instructions


def solve_one(instructions):
    target = "SHOVEL"

    def sweep():
        for instruction_list in instructions.values():
            for instruction in instruction_list:
                match instruction:
                    case Absolute(name, x, y):
                        coordinates[name] = x, y
                    case Relative(name, other, dx, dy) if other in coordinates:
                        x, y = coordinates[other]
                        coordinates[name] = x + dx, y + dy
                    case Between(name, first, second) if (
                        first in coordinates and second in coordinates
                    ):
                        x1, y1 = coordinates[first]
                        x2, y2 = coordinates[second]
                        coordinates[name] = (x1 + x2) // 2, (y1 + y2) // 2

    coordinates = {}
    while not target in coordinates:
        sweep()
    return ",".join(map(str, coordinates[target]))


def solve_two(instructions):
    target = "X"

    @dataclasses.dataclass
    class Equation:
        lhs: dict[str, fractions.Fraction]
        rhs: tuple[fractions.Fraction, fractions.Fraction]

        def __post_init__(self):
            self.lhs = collections.defaultdict(
                fractions.Fraction,
                {name: fractions.Fraction(coeff) for name, coeff in self.lhs.items()},
            )
            self.rhs = tuple(map(fractions.Fraction, self.rhs))

    # Turn instructions into list of equations
    equations = collections.deque()
    for instruction_list in instructions.values():
        for instruction in instruction_list:
            match instruction:
                case Absolute(name, x, y):
                    equations.append(Equation({name: 1}, (x, y)))
                case Relative(name, other, dx, dy):
                    equations.append(Equation({name: 1, other: -1}, (dx, dy)))
                case Between(name, first, second):
                    equations.append(Equation({name: 2, first: -1, second: -1}, (0, 0)))

    def eliminate_single_equation():
        pivot = equations.pop()
        varnames = collections.deque(pivot.lhs)
        if varnames[0] == target:
            if len(varnames) == 1:
                return tuple(pivot.rhs[dim] / pivot.lhs[target] for dim in range(2))
            else:
                varnames.rotate(-1)  # avoid eliminating the target
        pivot_name = varnames.popleft()
        for equation in equations:
            if (coeff := equation.lhs.pop(pivot_name, None)) is not None:
                factor = coeff / pivot.lhs[pivot_name]
                for name in varnames:
                    equation.lhs[name] -= factor * pivot.lhs[name]
                    if equation.lhs[name] == 0:
                        equation.lhs.pop(name)  # clean up zero coefficient
                equation.rhs = tuple(
                    equation.rhs[dim] - factor * pivot.rhs[dim] for dim in range(2)
                )

    while not (coordinate := eliminate_single_equation()):
        pass
    return ",".join(map(str, coordinate))


if __name__ == "__main__":
    input_data = read()
    print(solve_one(input_data))
    print(solve_two(input_data))
