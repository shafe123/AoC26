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

    candidates = [2026]
    for line in tqdm(data[::-1]):  # process backwards through the item
        # cut the beginning
        line = line[6:]
        condition = ""
        if "if" in line:
            line, condition = line.split(" if acc ")

        new_candidates = []
        for candidate in candidates:
            if line.startswith("acc"):  # handle acc +/- val
                new_val = candidate
                # flip the operands
                if "+ -" in line:
                    _, val = line.split(" + -")  # add instead of substract
                    new_val += int(val)
                elif "+" in line:
                    _, val = line.split(" + ")  # subtract instead of add
                    new_val -= int(val)
                else:
                    _, val = line.split(" - ")
                    new_val += int(val)

                if ("<" in condition and new_val < int(condition[2:])) or (
                    ">" in condition and new_val > int(condition[2:])
                ):
                    new_candidates.append(new_val)

                if ("<" in condition and candidate >= int(condition[2:])) or (
                    ">" in condition and candidate <= int(condition[2:])
                ):
                    new_candidates.append(candidate)

                if not condition:
                    new_candidates.append(new_val)

            else:  # handle val +/- acc
                if " + " in line:
                    val, _ = line.split(" + ")
                    new_val = candidate - int(val)
                elif " - " in line:
                    val, _ = line.split(" - ")
                    new_val = int(val) - candidate
                assert new_val is not None  # type: ignore

                if ("<" in condition and new_val < int(condition[2:])) or (
                    ">" in condition and new_val > int(condition[2:])
                ):
                    new_candidates.append(new_val)

                if ("<" in condition and candidate >= int(condition[2:])) or (
                    ">" in condition and candidate <= int(condition[2:])
                ):
                    new_candidates.append(candidate)

                if not condition:
                    new_candidates.append(new_val)
        candidates = list(set(new_candidates))

    return candidates


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("part", type=int)
    parser.add_argument("-t", "--test", action="store_true")

    args = parser.parse_args()
    if args.part == 2:
        print(len(part_two(args.test)))
    else:
        print(part_one(args.test))
