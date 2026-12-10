from utilities import *
from queue import PriorityQueue
from collections import namedtuple

Node = namedtuple("Node", ["coords", "h", "g", "f"])


def part_one(is_test=True):
    data = get_lines(10, is_test)
    all_sections = split_sections(data)  # type: ignore
    paths = []
    for section in all_sections:
        section_paths = []
        for maze_entry in section:
            for (start, end), maze in maze_entry.items():
                section_paths.append(a_star(start, end, maze))
        paths.append(sum([len(path) - 1 for path in section_paths]))
    return prod(paths)


def a_star(start, end, maze):
    h = heuristic(start, end)
    start_node = Node((start[0], start[1]), h, 0, h)
    parents = {}
    best_g = {start: 0}
    to_visit = PriorityQueue()
    to_visit.put((start_node.f, start_node))

    while not to_visit.empty():
        _, next_node = to_visit.get()
        if next_node.coords == end:
            return retrace(parents, end)

        # explore neighbors
        for direction in (1, 0), (0, 1), (-1, 0), (0, -1):  # down, right, up, left
            neighbor_coords = add_tuples(next_node.coords, direction)

            if maze[neighbor_coords[0]][neighbor_coords[1]] != "#":
                h = heuristic(neighbor_coords, end)
                g = next_node.g + 1
                f = h + g
                neighbor_node = Node(neighbor_coords, h, g, f)
                if neighbor_coords not in best_g or g < best_g[neighbor_coords]:
                    best_g[neighbor_coords] = g
                    parents[neighbor_coords] = next_node.coords
                    to_visit.put((f, neighbor_node))


def retrace(parents, end):
    path = [end]
    while path[-1] in parents:
        path.append(parents[path[-1]])
    path.reverse()
    return path


def manhattan_distance(a, b):
    return sum(abs(x1 - x2) for x1, x2 in zip(a, b))


def heuristic(current_position, end):
    return manhattan_distance(current_position, end)


def split_sections(
    data: list[str],
) -> list[list[dict[tuple[tuple[int, int], tuple[int, int]], list[str]]]]:
    # Split blocks into mazes start and end (row, column), grouped per block
    sections = []
    block = []

    data.append("")
    for line in data:
        if line:
            block.append(line)
            continue
        if not block:
            continue

        width = len(block[0])
        walls = [col for col in range(width) if all(row[col] == "#" for row in block)]

        block_mazes = []
        for left, right in zip(walls, walls[1:]):
            maze = [row[left : right + 1] for row in block]
            starts = [
                (r, c) for r, row in enumerate(maze) for c, char in enumerate(row) if char == "@"
            ]
            ends = [
                (r, c) for r, row in enumerate(maze) for c, char in enumerate(row) if char == "S"
            ]
            assert len(starts) == 1 and len(ends) == 1, "didn't find start,end points"
            block_mazes.append({(starts[0], ends[0]): maze})

        sections.append(block_mazes)
        block = []

    return sections


def part_two(is_test=True):
    data = get_lines(10, is_test)
    all_sections = split_sections(data)  # type: ignore
    counts = []
    for section in all_sections:
        starts, ends, mazes = [], [], []
        for maze_entry in section:
            for (start, end), maze in maze_entry.items():
                starts.append(start)
                ends.append(end)
                mazes.append(maze)
        counts.append(a_star_broadcast(tuple(starts), tuple(ends), mazes))
    return prod(counts)


def broadcast_step(positions, direction, mazes):
    # robots blocked by a wall stay put
    new_positions = []
    for position, maze in zip(positions, mazes):
        row, col = add_tuples(position, direction)
        if maze[row][col] != "#":
            new_positions.append((row, col))
        else:
            new_positions.append(position)
    return tuple(new_positions)


def broadcast_heuristic(positions, ends):
    # we cannot overestimate the cost so the farthest robot is the max
    return max(manhattan_distance(p, e) for p, e in zip(positions, ends))


def a_star_broadcast(starts, ends, mazes):
    # reframe the state as multiple starts / ends
    best_g = {starts: 0}
    to_visit = PriorityQueue()
    # pretty much everything else stays the same
    to_visit.put((broadcast_heuristic(starts, ends), 0, starts))

    while not to_visit.empty():
        _, g, positions = to_visit.get()
        if positions == ends:
            return g
        if g > best_g.get(positions, 0):  # stale entries
            continue

        for direction in (1, 0), (0, 1), (-1, 0), (0, -1):  # down, right, up, left
            neighbor = broadcast_step(positions, direction, mazes)
            new_g = g + 1
            if neighbor not in best_g or new_g < best_g[neighbor]:
                best_g[neighbor] = new_g
                f = new_g + broadcast_heuristic(neighbor, ends)
                to_visit.put((f, new_g, neighbor))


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
