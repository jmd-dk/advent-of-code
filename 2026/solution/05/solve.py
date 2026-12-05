import re
import sys


def read(stream=sys.stdin):
    token_pattern = re.compile(
        r"\[(?:"
        r"(?P<append>\d+)"
        r"|\*(?P<multiply>\d+)"
        r"|/(?P<divide>\d+)"
        r"|(?P<old>\d+)->(?P<replace>\d+)"
        r"|(?P<octal>oct)"
        r"|(?P<backspace>bksp)"
        r")\]"
    )

    def parse(m):
        match op := m.lastgroup:
            case "append":
                return lambda n: int(f"{n}{m[op]}")
            case "multiply":
                return lambda n: n * int(m[op])
            case "divide":
                return lambda n: n // int(m[op])
            case "replace":
                return lambda n: int(str(n).replace(m["old"], m[op]))
            case "octal":
                return lambda n: int(f"{n:o}")
            case "backspace":
                return lambda n: n // 10

    return [parse(m) for m in token_pattern.finditer(stream.read())]


def solve_one(buttons):
    num_presses = 3

    states = {0}
    for _ in range(num_presses):
        states |= {press(state) for state in states for press in buttons}
    return sum(states)


def solve_two(buttons):
    num_digits_max = 4

    states = {0}
    while True:
        num_states = len(states)
        states |= {
            new_state
            for state in states
            for press in buttons
            if len(str(new_state := press(state))) <= num_digits_max
        }
        if len(states) == num_states:
            break
    return sum(states)


if __name__ == "__main__":
    input_data = read()
    print(solve_one(input_data))
    print(solve_two(input_data))
