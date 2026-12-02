from utilities import *
from collections import Counter

def part_one(is_test=True):
    data = get_lines(2, is_test)
    program = data[0]
    pattern_lookup = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    adj_mat = [ # probably a cleaner way to do this but I'm tired
        #r, o, y, g, b, v
        [6, 1, 2, 3, 4, 5], # r
        [5, 6, 1, 2, 3, 4], # o
        [4, 5, 6, 1, 2, 3], # y
        [3, 4, 5, 6, 1, 2], # g
        [2, 3, 4, 5, 6, 1], # b
        [1, 2, 3, 4, 5, 6], # v
    ]

    current_pos = 0
    last_char = "r"
    jumps = []
    for curr_char in program:
        jump = adj_mat[pattern_lookup[last_char]][pattern_lookup[curr_char]]
        print(f"{last_char} to {curr_char} is {jump}")
        current_pos = current_pos + jump
        jumps.append(jump)
        last_char = curr_char

    return current_pos, jumps

print(part_one(False))