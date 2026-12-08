from utilities import *
from math import sqrt
from collections import deque


def part_one(is_test=True):
    data = get_lines(6, is_test)

    IDs, adj_mat = build_grid(data)

    # print_grid(adj_mat, 5)

    corners = get_corners(IDs, adj_mat)

    # find the node via BFS that is equidistant to all corners
    # the center of the square is the length of the side - 1 (manhattan distance)
    side = sqrt(len(IDs)) - 1
    finals = []
    for node in corners:
        final = bfs(node, side, adj_mat)
        finals.append(final)

    # center is the intersection of all finals
    result = set(finals[0])
    for final in finals[1:]:
        result.intersection_update(set(final))
    assert len(result) == 1

    return IDs[list(result)[0]]


def get_corners(IDs, adj_mat) -> list[int]:
    # find the corners of the grid (num_connections = 2)
    corners = []
    for index, row in enumerate(adj_mat):
        if sum(row) == 2:
            corners.append(index)

    print(f"corners: {[IDs[corner] for corner in corners]}")
    return corners


def build_grid(data):
    # find the unique IDs present in the input
    IDs = set()
    for line in data:
        start, end = line.split("-")  # type: ignore
        if "," in end:
            connections = end.split(",")
        else:
            connections = [end]
        IDs.add(start)
        IDs.update(connections)

    # create an adj matrix
    IDs = sorted(IDs, key=lambda x: int(x))
    print(f"IDs: {IDs}")

    size = len(IDs)
    adj_mat = [[0 for _ in range(size)] for _ in range(size)]
    for line in data:
        start, end = line.split("-")  # type: ignore
        if "," in end:
            connections = end.split(",")
        else:
            connections = [end]

        for val in connections:  # bi-directional graph
            adj_mat[IDs.index(start)][IDs.index(val)] = 1
            adj_mat[IDs.index(val)][IDs.index(start)] = 1
    return IDs, adj_mat


def bfs(start, depth, matrix):
    # get all the nodes that are at specific depth in an adjancency matrix starting at start
    queue = deque([(start, 0)])
    visited = {start}
    result = []

    while queue:
        node, distance = queue.popleft()

        if distance == depth:
            result.append(node)
            continue

        for neighbor, connected in enumerate(matrix[node]):
            if connected and neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return result


def bfs_distances(start, matrix):
    distances = [-1] * len(matrix)
    distances[start] = 0
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor, connected in enumerate(matrix[node]):
            if connected and distances[neighbor] == -1:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


def part_two(is_test=True):
    data = get_lines(6, is_test)
    IDs, adj_mat = build_grid(data)
    side = int(sqrt(len(IDs)) - 1)

    if is_test:
        desired_coords = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    else:
        desired_coords = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    corners = get_corners(IDs, adj_mat)
    coords = [(-1, -1)] * len(IDs)  # store each ID's coordinate

    # pick one corner as a base
    base = IDs[corners[0]]
    coords[IDs.index(base)] = (0, 0)

    # find another corner (that's the +x)
    opp_corners = list(set(bfs(corners[0], side, adj_mat)).intersection(set(corners)))
    assert len(opp_corners) == 2
    pos_x = opp_corners[0]

    # the other corner is +y
    pos_y = opp_corners[1]

    # the last corner is +x, +y
    pos_x_y = list(set(corners).difference([base, pos_x, pos_y]))[0]

    # find the desired IDs current coords in this arbitrary system
    from_base = bfs_distances(corners[0], adj_mat)
    from_x_corner = bfs_distances(pos_x, adj_mat)

    for light_id in desired_coords:
        index = IDs.index(light_id)
        d_base = from_base[index]
        d_x = from_x_corner[index]

        # some fancy manhattan math
        x = (d_base - d_x + side) // 2
        y = d_base - x
        coords[index] = (x, y)

    print([coords[IDs.index(ID)] for ID in desired_coords])

    # reflect / rotate as necessary to get satisfied conditions
    # (x, y), (-y, x), (-x, -y), (y, -x)
    # (x, -y), (-x, y), (y, x), (-y, -x)
    orientations = [
        lambda x, y: (x, y),
        lambda x, y: (-y, x),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (x, -y),
        lambda x, y: (-x, y),
        lambda x, y: (y, x),
        lambda x, y: (-y, -x),
    ]

    for orient in orientations:
        # calculate delta for first coordinate
        x1, y1 = orient(*coords[IDs.index("1")])
        dx = desired_coords["1"][0] - x1
        dy = desired_coords["1"][1] - y1

        # try that delta on the other orientations
        matches = True
        for light_id, desired in desired_coords.items():
            x, y = orient(*coords[IDs.index(light_id)])
            if (x + dx, y + dy) != desired:
                matches = False
                break

        # if they all work, we found the right one
        if matches:
            break

    # now apply to our target
    target = "7" if is_test else "2026"
    index = IDs.index(target)
    d_base = from_base[index]
    d_x = from_x_corner[index]

    x = (d_base - d_x + side) // 2
    y = d_base - x
    x, y = orient(x, y)  # type: ignore
    return (x + dx, y + dy)  # type: ignore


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
