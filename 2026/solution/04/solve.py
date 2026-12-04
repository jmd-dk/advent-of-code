import collections
import itertools
import sys


def read(stream=sys.stdin):
    return [line.rstrip() for line in stream]


def solve_one(barcodes):
    def get_smallest_instructions(barcode):
        def check(instructions):
            return all(
                target in ("?", instruction)
                for instruction, target in zip(itertools.cycle(instructions), barcode)
            )

        uniques = set(barcode) - {"?"}
        if len(uniques) == 0:  # special case of pure ???
            return "r"
        possible_instructions = (
            instructions
            for n in itertools.count(len(uniques))
            for instructions in itertools.product(uniques, repeat=n)
            if len(set(instructions)) == len(uniques)
        )
        return next(filter(check, possible_instructions))

    return sum(len(get_smallest_instructions(barcode)) for barcode in barcodes)


def solve_two(barcodes):
    barcode = "".join(barcodes)
    colors_barcode = collections.defaultdict(list)
    for i, c in enumerate(barcode):
        if c != "?":
            colors_barcode[c].append(i)
    if not colors_barcode:  # special case of pure ???
        return 1

    def check(num_instructions):
        unoccupied = set(range(num_instructions))
        for indices_barcode in colors_barcode.values():
            indices_instructions = {
                index_barcode % num_instructions for index_barcode in indices_barcode
            }
            if not (indices_instructions <= unoccupied):
                # Required indices already occupied
                return False
            unoccupied -= indices_instructions
        return True

    return next(filter(check, itertools.count(len(colors_barcode))))


if __name__ == "__main__":
    input_data = read()
    print(solve_one(input_data))
    print(solve_two(input_data))
