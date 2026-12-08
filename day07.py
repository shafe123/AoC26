from utilities import *


class Location:
    def __init__(self, location: str, line: str) -> None:
        self.letter = location
        # print(f"Created {self.letter} ", end="")

        if "at" in line:
            text_coords = line[5:]
            self.coords = tuple(int(x) for x in text_coords.split(","))
            # print(f"coords {self.coords} ", end="")

        elif "between" in line:
            self.depends = line[len("is between ") :].split(" and ")
            # print(f"depends {self.depends} ", end="")

        elif "from" in line:
            self.depends = [line[line.index(" from") + 6 :]]
            self.delta = tuple(int(x) for x in line[3 : line.index(" from")].split(","))
            # print(f"depends {self.depends} ", end="")
            # print(f"delta {self.delta} ", end="")

        # print()


def part_one(is_test=True):
    data = get_lines(7, is_test)

    # build all lines
    location_lines = {}
    for line in data:
        location, rest = line.split(" ", 1)  # type: ignore
        location_lines[location] = Location(location, rest)

    resolve_coords(location_lines["SHOVEL"], location_lines, 0)
    print(location_lines["SHOVEL"].coords)


def resolve_coords(node: Location, directory: dict[str, Location], depth) -> tuple:
    if hasattr(node, "coords"):
        return node.coords

    print(f'{"|  " * depth} Calculating {node.letter}')

    if hasattr(node, "depends") and hasattr(node, "delta"):
        coord_1 = resolve_coords(directory[node.depends[0]], directory, depth + 1)
        delta = node.delta
        result = add_tuples(coord_1, delta)
        print(f'{"|  " * depth} delta is {coord_1} + {delta} for {result}')
        node.coords = result
        return node.coords

    elif hasattr(node, "depends"):
        coord_1 = resolve_coords(directory[node.depends[0]], directory, depth + 1)
        coord_2 = resolve_coords(directory[node.depends[1]], directory, depth + 1)
        result = ((coord_1[0] + coord_2[0]) // 2, (coord_1[1] + coord_2[1]) // 2)
        print(f'{"|  " * depth} between is {coord_1} and {coord_2} for {result}')
        node.coords = result
        return node.coords

    raise NotImplementedError()


def part_two(is_test=True):
    data = get_lines(7, is_test)

    # build all lines
    location_lines = {}
    for line in data:
        location, rest = line.split(" ", 1)  # type: ignore
        location_lines[location] = Location(location, rest)

    # I am not a Gauss Jordan expert so I plan on following the inspiration here:
    # https://www.reddit.com/r/adventofcode/s/9uD5mvPTzy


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
