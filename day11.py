from utilities import *
from tqdm import tqdm


def part_one(is_test=True):
    data = get_lines(11, is_test)
    state = {"acc": 2026}
    for line in data:
        if "if" in line:
            line += " else acc"  # the if has lower precedence, so not 0 here
        # print(line)
        exec(line, {}, state)
        # print(state["acc"])
    return state["acc"]


def part_two(is_test=True):
    data: list[str] = get_lines(11, is_test)  # type: ignore

    candidates = [(2026, 2026)]
    for line in tqdm(data[::-1]):  # process backwards through the item
        line = line[6:]
        condition = ""
        if "if" in line:
            line, condition = line.split(" if acc ")

        left, operator, right = line.split()
        if left == "acc" and operator == "+":
            offset = -int(right)
            reflect = False
        elif left == "acc" and operator == "-":
            offset = int(right)
            reflect = False
        elif right == "acc" and operator == "+":
            offset = -int(left)
            reflect = False
        elif right == "acc" and operator == "-":
            offset = int(left)
            reflect = True

        if condition:
            comparison, value = condition.split()
            threshold = int(value)

        new_candidates = []
        for start, end in candidates:
            if reflect:
                new_start, new_end = offset - end, offset - start
            else:
                new_start, new_end = start + offset, end + offset

            if condition:
                if comparison == "<":
                    new_end = min(new_end, threshold - 1)
                    start = max(start, threshold)
                else:
                    new_start = max(new_start, threshold + 1)
                    end = min(end, threshold)
                if start <= end:
                    new_candidates.append((start, end))

            if new_start <= new_end:
                new_candidates.append((new_start, new_end))

        candidates = []
        for start, end in sorted(new_candidates):
            if candidates and start <= candidates[-1][1] + 1:
                previous_start, previous_end = candidates[-1]
                candidates[-1] = (previous_start, max(previous_end, end))
            else:
                candidates.append((start, end))

    return candidates


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("part", type=int)
    parser.add_argument("-t", "--test", action="store_true")

    args = parser.parse_args()
    if args.part == 2:
        print(sum(end - start + 1 for start, end in part_two(args.test)))
    else:
        print(part_one(args.test))
