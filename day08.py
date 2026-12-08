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


def part_two(is_test=True):
    data = get_lines(8, is_test)
    seed = str(data[0][6:])
    # that happens to be more memory than I have available in the universe...
    start = int(data[1][16:])  # + 100_000_000_000_000  # type: ignore
    length = int(data[2][17:])  # type: ignore
    print(seed, start, length)

    password = seed
    step = 0
    # I think I can delete the first step letters every iteration
    while len(password) < start + length:
        print(step)
        print(password[:1], "", end="")  # discard
        print(password[1:], "", end="")  # keep
        print(password[0 : step + 1][::-1])  # add
        password = password[1:] + password[0 : step + 1][::-1]
        start -= 1
        # print(f"New start: {start}")
        step += 1
    print(len(password))
    return password[start - 1 : start + length - 1]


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
