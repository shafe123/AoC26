from utilities import *


def min_num_instructions(barcode: str) -> int:
    # basically take the barcode and keep slicing it at different sizes
    # look at the nth character in each slice and they should be the same
    # i.e. the size of their set should be 1 (or 0 if they're question marks)
    for size in range(1, len(barcode) + 1):
        if all(len(set(barcode[offset::size]) - {"?"}) <= 1 for offset in range(size)):
            return size

    # we should never get here
    raise Exception()


def part_one(is_test=True):
    data = get_lines(4, is_test)

    min_sizes = []
    for original_line in data:
        min_sizes.append(min_num_instructions(original_line)) # type: ignore

    return sum(min_sizes), min_sizes


# print(part_one(False))


def part_two(is_test=True):
    data = get_lines(4, is_test)
    long_line = "".join(data) # type: ignore
    return min_num_instructions(long_line)    


print(part_two(False))