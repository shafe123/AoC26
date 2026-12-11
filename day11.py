from utilities import *


def part_one(is_test=True):
    data = get_lines(11, is_test)
    state = {"acc": 2026}
    for line in data:
        if "if" in line:
            line += " else acc" # the if has lower precedence, so not 0 here
        # print(line)
        exec(line, {}, state)
        # print(state["acc"])
    return state["acc"]


def part_two(is_test=True):
    data = get_lines(11, is_test)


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
