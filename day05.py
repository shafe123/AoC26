from utilities import *
from itertools import product
from collections import deque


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


def repl(current: str, val: str, limit=False):
    orig, new = val.split("->")
    return current.replace(orig, new)


def app(current: str, val: str, limit=False) -> str:
    if len(current) <= 3:
        return current + val
    return current


def mult(current: str, val: str, limit=False) -> str:
    result = int(current) * int(val[1:])
    if limit and result > 9999:
        return current
    return str(result)


def div(current: str, val: str, limit=False) -> str:
    return str(int(current) // int(val[1:]))


def octal(current: str, limit=False) -> str:
    result = oct(int(current))
    if limit and len(result) > 6:  # add two here because octal starts with '0o'
        return current
    return result[2:]


def bksp(current: str, limit=False) -> str:
    if len(current) == 1:
        return "0"

    return current[:-1]


def part_two(is_test=True):
    data = get_lines(5, is_test)
    buttons = data[0].replace("[", "").replace("]", "").split()  # type: ignore

    numbers = set()
    previous_size = 0
    difference = deque([1] * 30, maxlen=30)
    for size in range(1, 20):  # just try 20?
        for choice in product(buttons, repeat=size):
            current_val = "0"
            # print(choice)

            for op in choice:
                if "*" in op:
                    current_val = mult(current_val, op, True)
                elif "/" in op:
                    current_val = div(current_val, op, True)
                elif "->" in op:
                    current_val = repl(current_val, op, True)
                elif "oct" in op:
                    current_val = octal(current_val, True)
                elif "bksp" in op:
                    current_val = bksp(current_val, True)
                else:
                    current_val = app(current_val, op, True)
                # print(current_val)

            # print(current_val)
            # print()
            numbers.add(int(current_val))
        difference.append(len(numbers) - previous_size)
        previous_size = len(numbers)
        if (
            sum(difference) == 0
        ):  # only stop if we have finished adding numbers after len(deque) attempts
            break
    return sorted(numbers), sum(numbers)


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
