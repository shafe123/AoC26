from utilities import *
from itertools import chain


def get_tree_dict(string_rep: list[list[str]]) -> dict[int, list[tuple[int, int]]]:
    # store trees as a dictionary where each key is a row and the values is a list of tree coords
    # in that row
    trees = {}
    for row_count, row in enumerate(string_rep):
        trees[row_count] = []

        for col_count, character in enumerate(row):
            if character == "#":
                trees[row_count].append((row_count, col_count))

    return trees


def get_tree_list(string_rep: list[list[str]]) -> list[tuple[int, int]]:
    trees = []
    for row_count, row in enumerate(string_rep):
        for col_count, character in enumerate(row):
            if character == "#":
                trees.append((row_count, col_count))

    return trees


def check_square(
    row: int, tree: int, tree_dict: dict[int, list[tuple[int, int]]]
) -> list[tuple[int, int, int, int]]:
    squares = []

    # this is the top-left corner of the square
    start_row, start_col = tree_dict[row][tree]

    # evaluate the possible top-right corners sequentially
    for target_tree in tree_dict[row][tree + 1 :]:
        target_row, target_col = target_tree

        # find next tree in this row
        distance = target_col - start_col

        # try find the other corners
        other_row = start_row + distance
        try:
            bottom_left = tree_dict[other_row].index((other_row, start_col))
            bottom_right = tree_dict[other_row].index((other_row, target_col))
            # store the four x-y coords
            squares.append((start_row, start_col, other_row, target_col))
        except:
            # if either corner is not found, it's not a square
            continue

    return squares


def part_one(is_test=True):
    data = get_lines(3, is_test, split_str=True)
    tree_dict = get_tree_dict(data)  # type: ignore

    total_squares = []
    for row, trees in tree_dict.items():
        for tree_index, (tree_row, tree_col) in enumerate(
            trees[:-1]
        ):  # last tree cannot be a square
            total_squares.extend(check_square(row, tree_index, tree_dict))

    return total_squares


# result = part_one(False)
# print(result)
# print(len(result))


def check_parallelogram(start: tuple[int, int], over: int, down: int, grid: list[list[str]]):
    # assuming top left corner
    start_row, start_col = start

    top_right_coord = (start_row + down, start_col + over)
    bottom_left_coord = (start_row + over, start_col - down)
    bottom_right_coord = (start_row + down + over, start_col + over - down)

    # print(
    #     f"Other coords for {start}:  {top_right_coord}, {bottom_left_coord}, {bottom_right_coord}"
    # )

    if any(
        [
            digit < 0 or digit > len(grid)
            for digit in chain.from_iterable(
                (top_right_coord, bottom_left_coord, bottom_right_coord)
            )
        ]
    ):
        # print("-- Outside bounds")
        return tuple()

    try:
        top_right = grid[top_right_coord[0]][top_right_coord[1]]
        bottom_right = grid[bottom_right_coord[0]][bottom_right_coord[1]]
        bottom_left = grid[bottom_left_coord[0]][bottom_left_coord[1]]
    except:
        # print("-- Index error")
        return tuple()

    if not all([elem == "#" for elem in [top_right, bottom_right, bottom_left]]):
        # print(f"-- Not all trees: {top_right}, {bottom_left}, {bottom_right}")
        return tuple()

    # print("-- Artificial tree found")
    return tuple(sorted((start, top_right_coord, bottom_left_coord, bottom_right_coord)))


def part_two(is_test=True):
    data = get_lines(3, is_test, split_str=True)
    tree_list = get_tree_list(data)  # type: ignore

    total_squares = set()
    for index, (row, col) in enumerate(tree_list):
        # iterate through each possible pairing to the right and down of current tree
        for other_row, other_col in tree_list[index + 1 :]:
            if other_col < col or other_row < row:
                continue
            result = check_parallelogram((row, col), other_col - col, other_row - row, data)  # type: ignore
            if result:
                total_squares.add(result)

    return total_squares


result = part_two(False)
print(result)
print(len(result))
