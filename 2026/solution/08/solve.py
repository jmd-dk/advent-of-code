import itertools
import math
import re
import sys


def read(stream=sys.stdin):
    seed = re.match(r".+ (\w+)", stream.readline())[1]
    password_start = int(re.match(r".+ (\d+)", stream.readline())[1])
    password_length = int(re.match(r".+ (\d+)", stream.readline())[1])
    return seed, password_start, password_length


def solve_one(seed, password_start, password_length):
    s = seed
    for i in itertools.count(1):
        if len(s) >= password_start + password_length - 1:
            break
        s += s[i - 1 : 2 * i - 1][::-1]
    return s[password_start - 1 : password_start + password_length - 1]


def solve_two(seed, password_start, password_length):
    """
    How large is each iteration of the big string `s`?
        len(sᵢ) = len(seed) + 1 + 2 + ... + i
                = len(seed) + i * (i + 1) / 2

    How to recurse backwards for lookup in `s` at position n (1-based indexing)?
        n ≤ len(seed): s[n] = seed[n]
        n > len(seed): s[n] = s[i + (     n - len(sᵢ₋₁))      - 1]  # without reversing
        n > len(seed): s[n] = s[i + (i - (n - len(sᵢ₋₁)) + 1) - 1]  # with reversing
                            = s[2 * i - n + len(sᵢ₋₁)]

    At which iteration does `s` grow large enough to contain `n` characters?
        n ≤ len(seed): i = 0
        n > len(seed): n ≤ len(sᵢ)  # choose smallest `i`
                     ⇨ i = ⌈(-1 +  sqrt(1 + 8 * (n - len(seed)))) / 2⌉
                         = ⌊( 1 + isqrt(    8 * (n - len(seed)))) / 2⌋
    """

    password_start += 100_000_000_000_000

    def lookup(n):
        if n <= len(seed):
            return seed[n - 1]
        i = (1 + math.isqrt(8 * (n - len(seed)))) // 2
        len_s_prev = len(seed) + (i - 1) * i // 2
        return lookup(2 * i - n + len_s_prev)

    return "".join(lookup(n) for n in range(password_start, password_start + password_length))


if __name__ == "__main__":
    input_data = read()
    print(solve_one(*input_data))
    print(solve_two(*input_data))
