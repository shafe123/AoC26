from utilities import *
from enum import Enum


class Direction(Enum):
    Down = (+1, 0)
    Left = (0, -1)
    Right = (0, +1)
    Up = (-1, 0)


def part_one(is_test=True):
    data: list[list[str]] = get_lines(9, is_test, split_str=True)  # type: ignore
    must_connect, possible_connections = build_traces(data)

    propogate_traces(data, must_connect, possible_connections)

    print_grid(data, 2)
    print_time = calculate_print(data)

    return print_time


def propogate_traces(data, must_connect, possible_connections):
    changes = [(-1, -1)]
    # now propagate until there are no changes
    while changes:
        changes = []
        for row_index in range(len(data)):
            for col_index in range(len(data[0])):
                if data[row_index][col_index] != ".":
                    continue

                required = must_connect[row_index][col_index]
                if len(required) == 2:
                    possible_connections[row_index][col_index] = required.copy()

                if len(possible_connections[row_index][col_index]) == 2:
                    changes.append((row_index, col_index))
                    if possible_connections[row_index][col_index] == {
                        Direction.Up,
                        Direction.Right,
                    }:
                        data[row_index][col_index] = "L"
                        process_L(data, possible_connections, must_connect, row_index, col_index)
                    elif possible_connections[row_index][col_index] == {
                        Direction.Up,
                        Direction.Left,
                    }:
                        data[row_index][col_index] = "J"
                        process_J(data, possible_connections, must_connect, row_index, col_index)
                    elif possible_connections[row_index][col_index] == {
                        Direction.Down,
                        Direction.Right,
                    }:
                        data[row_index][col_index] = "F"
                        process_F(data, possible_connections, must_connect, row_index, col_index)
                    elif possible_connections[row_index][col_index] == {
                        Direction.Down,
                        Direction.Left,
                    }:
                        data[row_index][col_index] = "7"
                        process_7(data, possible_connections, must_connect, row_index, col_index)
                    elif possible_connections[row_index][col_index] == {
                        Direction.Up,
                        Direction.Down,
                    }:
                        data[row_index][col_index] = "|"
                        process_pipe(data, possible_connections, must_connect, row_index, col_index)
                    elif possible_connections[row_index][col_index] == {
                        Direction.Left,
                        Direction.Right,
                    }:
                        data[row_index][col_index] = "-"
                        process_hyphen(
                            data, possible_connections, must_connect, row_index, col_index
                        )


def build_traces(data):
    # for each cell, keep track of how many possible connectinos there are
    # ignore existing traces for now
    must_connect = []
    possible_connections = []
    for row_index in range(len(data)):
        must_row = []
        possible_row = []
        for col_index in range(len(data[0])):
            must_row.append(set())
            if row_index == 0 and col_index == 0:  # top-left
                possible_row.append({Direction.Down, Direction.Right})
            elif row_index == len(data) - 1 and col_index == 0:  # bottom-left
                possible_row.append({Direction.Up, Direction.Right})
            elif row_index == len(data) - 1 and col_index == len(data[0]) - 1:  # bottom-right
                possible_row.append({Direction.Up, Direction.Left})
            elif row_index == 0 and col_index == len(data[0]) - 1:  # top-right
                possible_row.append({Direction.Down, Direction.Left})
            elif row_index == 0:  # top row
                possible_row.append({Direction.Down, Direction.Left, Direction.Right})
            elif row_index == len(data) - 1:  # bottom row
                possible_row.append({Direction.Up, Direction.Left, Direction.Right})
            elif col_index == 0:  # left column
                possible_row.append({Direction.Right, Direction.Up, Direction.Down})
            elif col_index == len(data[0]) - 1:  # right column
                possible_row.append({Direction.Left, Direction.Up, Direction.Down})
            else:  # base case
                possible_row.append({Direction.Down, Direction.Left, Direction.Up, Direction.Right})
        possible_connections.append(possible_row)
        must_connect.append(must_row)

    # now process known traces / damage
    for row_index in range(len(data)):
        for col_index in range(len(data[0])):
            process_trace(data, possible_connections, must_connect, row_index, col_index)
    return must_connect, possible_connections


def calculate_print(data):
    print_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    print_time = 0
    for row_index in range(len(data)):
        for col_index in range(len(data[0])):
            character = data[row_index][col_index]
            if character not in {".", "#"}:
                print_time += print_times[data[row_index][col_index]] * (
                    1 + row_index + 1000 * col_index
                )
    return print_time


def process_trace(data, possible_connections: list[list[set]], must_connect, row_index, col_index):
    if data[row_index][col_index] == "#":
        possible_connections[row_index][col_index] = set()
        cannot_connect_from_up(data, possible_connections, row_index, col_index)
        cannot_connect_from_down(data, possible_connections, row_index, col_index)
        cannot_connect_from_left(data, possible_connections, row_index, col_index)
        cannot_connect_from_right(data, possible_connections, row_index, col_index)
    if data[row_index][col_index] == "L":
        process_L(data, possible_connections, must_connect, row_index, col_index)
    if data[row_index][col_index] == "F":
        process_F(data, possible_connections, must_connect, row_index, col_index)
    if data[row_index][col_index] == "7":
        process_7(data, possible_connections, must_connect, row_index, col_index)
    if data[row_index][col_index] == "J":
        process_J(data, possible_connections, must_connect, row_index, col_index)
    if data[row_index][col_index] == "|":
        process_pipe(data, possible_connections, must_connect, row_index, col_index)
    if data[row_index][col_index] == "-":
        process_hyphen(data, possible_connections, must_connect, row_index, col_index)


def process_hyphen(data, possible_connections: list[list[set]], must_connect, row_index, col_index):
    possible_connections[row_index][col_index] = {Direction.Left, Direction.Right}
    cannot_connect_from_up(data, possible_connections, row_index, col_index)
    cannot_connect_from_down(data, possible_connections, row_index, col_index)
    must_connect_from_left(data, must_connect, row_index, col_index)
    must_connect_from_right(data, must_connect, row_index, col_index)


def process_pipe(data, possible_connections, must_connect, row_index, col_index):
    possible_connections[row_index][col_index] = {Direction.Up, Direction.Down}
    cannot_connect_from_left(data, possible_connections, row_index, col_index)
    cannot_connect_from_right(data, possible_connections, row_index, col_index)
    must_connect_from_up(data, must_connect, row_index, col_index)
    must_connect_from_down(data, must_connect, row_index, col_index)


def process_J(data, possible_connections, must_connect, row_index, col_index):
    possible_connections[row_index][col_index] = {Direction.Up, Direction.Left}
    cannot_connect_from_right(data, possible_connections, row_index, col_index)
    cannot_connect_from_down(data, possible_connections, row_index, col_index)
    must_connect_from_up(data, must_connect, row_index, col_index)
    must_connect_from_left(data, must_connect, row_index, col_index)


def process_7(data, possible_connections, must_connect, row_index, col_index):
    possible_connections[row_index][col_index] = {Direction.Left, Direction.Down}
    cannot_connect_from_up(data, possible_connections, row_index, col_index)
    cannot_connect_from_right(data, possible_connections, row_index, col_index)
    must_connect_from_left(data, must_connect, row_index, col_index)
    must_connect_from_down(data, must_connect, row_index, col_index)


def process_F(data, possible_connections, must_connect, row_index, col_index):
    possible_connections[row_index][col_index] = {Direction.Down, Direction.Right}
    cannot_connect_from_up(data, possible_connections, row_index, col_index)
    cannot_connect_from_left(data, possible_connections, row_index, col_index)
    must_connect_from_down(data, must_connect, row_index, col_index)
    must_connect_from_right(data, must_connect, row_index, col_index)


def process_L(data, possible_connections, must_connect, row_index, col_index):
    possible_connections[row_index][col_index] = {Direction.Up, Direction.Right}
    cannot_connect_from_left(data, possible_connections, row_index, col_index)
    cannot_connect_from_down(data, possible_connections, row_index, col_index)
    must_connect_from_up(data, must_connect, row_index, col_index)
    must_connect_from_right(data, must_connect, row_index, col_index)


def must_connect_from_right(data, must_connect, row_index, col_index):
    if col_index + 1 < len(data[0]):
        must_connect[row_index][col_index + 1].add(Direction.Left)


def must_connect_from_left(data, must_connect, row_index, col_index):
    if col_index - 1 >= 0:
        must_connect[row_index][col_index - 1].add(Direction.Right)


def must_connect_from_down(data, must_connect, row_index, col_index):
    if row_index + 1 < len(data):
        must_connect[row_index + 1][col_index].add(Direction.Up)


def must_connect_from_up(data, must_connect, row_index, col_index):
    if row_index - 1 >= 0:
        must_connect[row_index - 1][col_index].add(Direction.Down)


def cannot_connect_from_right(data, possible_connections, row_index, col_index):
    if col_index + 1 < len(data[0]):
        possible_connections[row_index][col_index + 1].discard(Direction.Left)


def cannot_connect_from_left(data, possible_connections, row_index, col_index):
    if col_index - 1 >= 0:
        possible_connections[row_index][col_index - 1].discard(Direction.Right)


def cannot_connect_from_down(data, possible_connections, row_index, col_index):
    if row_index + 1 < len(data):
        possible_connections[row_index + 1][col_index].discard(Direction.Up)


def cannot_connect_from_up(data, possible_connections, row_index, col_index):
    if row_index - 1 >= 0:
        possible_connections[row_index - 1][col_index].discard(Direction.Down)


from copy import deepcopy


def part_two(is_test=True):
    data: list[list[str]] = get_lines(9, is_test, split_str=True)  # type: ignore
    must_connect, possible_connections = build_traces(data)

    propogate_traces(data, must_connect, possible_connections)  # from part one

    originals = [deepcopy(data), deepcopy(must_connect), deepcopy(possible_connections)]

    remaining_dots = [
        [row, col]
        for row in range(len(data))
        for col in range(len(data[row]))
        if data[row][col] == "." and len(possible_connections[row][col]) >= 3
    ]
    while remaining_dots:
        # pick one of the dots and pick a valid trace for that position

        # propogate traces

        # quit if we find a solution (no more dots at all)

        # try next solution if there are any dots that validate constraints (i.e. less than 2 possible connections)

        # oh, also need to ensure that pipe is fully connected... (we could have closed loops using current method)
        pass

    print_grid(data, 2)
    print_time = calculate_print(data)

    return print_time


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
