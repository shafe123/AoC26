from utilities import *


def part_one(is_test=True):
    data = get_lines(8, is_test)
    seed = str(data[0][6:])
    start = int(data[1][16:])  # type: ignore
    length = int(data[2][17:])  # type: ignore
    print(seed, start, length)

    password = seed
    step = 0
    while len(password) < start + length:
        print(step)
        print(password, "", end="")
        print(password[step : step * 2 + 1][::-1])  # add
        password = password + password[step : step * 2 + 1][::-1]
        step += 1
    print(len(password))
    return password[start - 1 : start + length - 1]


from math import isqrt


def get_char_from_pos(seed, pos):
    while pos >= len(seed):
        # using the inverse triangle formula to reduce the index
        # to its associated character
        N = (isqrt(1 + 8 * (pos - len(seed))) - 1) // 2
        pos = 2 * N - pos + len(seed) + N * (N + 1) // 2
    return seed[pos]


def part_two(is_test=True):
    data = get_lines(8, is_test)
    seed = str(data[0][6:])
    # that happens to be more memory than I have available in the universe...
    start = int(data[1][16:])  # + 100_000_000_000_000  # type: ignore
    length = int(data[2][17:])  # type: ignore
    print(seed, start, length)

    chars = [
        get_char_from_pos(seed, index - 1 + 100000000000000)
        for index in range(start, start + length)
    ]
    password = "".join(chars)
    return password


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("part", type=int)
    parser.add_argument("-t", "--test", action="store_true")

    args = parser.parse_args()
    if args.part == 2:
        print(part_two(args.test))
    else:
        print(part_one(args.test))
