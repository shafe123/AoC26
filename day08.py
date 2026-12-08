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
        password = password + password[step : step * 2 + 1][::-1]
        # print(password)
        step += 1
    return password[start-1:start+length-1]


def part_two(is_test=True):
    data = get_lines(8, is_test)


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
