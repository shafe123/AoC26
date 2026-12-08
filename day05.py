from utilities import *
from itertools import product


def part_one(is_test=True):
    data = get_lines(5, is_test)
    buttons = data[0].replace("[", "").replace("]", "").split()  # type: ignore
    print(buttons)

    numbers = set()
    for size in range(1, 4):
        for choice in product(buttons, repeat=size):
            current_val = "0"
            print(choice)

            for op in choice:
                if "*" in op:
                    current_val = mult(current_val, op)
                elif "/" in op:
                    current_val = div(current_val, op)
                elif "->" in op:
                    current_val = repl(current_val, op)
                elif "oct" in op:
                    current_val = octal(current_val)
                elif "bksp" in op:
                    current_val = bksp(current_val)
                else:
                    current_val = app(current_val, op)
                print(current_val)

            print(current_val)
            print()
            numbers.add(int(current_val))

    return sorted(numbers), sum(numbers)


def repl(current: str, val: str):
    orig, new = val.split("->")
    return current.replace(orig, new)


def app(current: str, val: str) -> str:
    return current + val


def mult(current: str, val: str) -> str:
    return str(int(current) * int(val[1:]))


def div(current: str, val: str) -> str:
    return str(int(current) // int(val[1:]))


def octal(current: str) -> str:
    return oct(int(current))[2:]


def bksp(current: str) -> str:
    if len(current) == 1:
        return "0"

    return current[:-1]


def part_two(is_test=True):
    data = get_lines(5, is_test)
    buttons = data[0].replace("[", "").replace("]", "").split()  # type: ignore


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("part", type=int)
    parser.add_argument("-t", '--test', action='store_true')

    args = parser.parse_args()
    if args.part == 2:
        print(part_two(args.test))
    else:
        print(part_one(args.test))
