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

# print(part_one(False))

def part_two(is_test=True):
    data = get_lines(2, is_test)
    program = data[0]
    pattern = "rvbgyo" # this maximizes the distance per letter

    # key intuition is that any 'program' simplifies down to 
    # (distance from previous letter) + 6 * (number of repeated current letter)
    # sum for each letter
    # 
    # exception is 'r' which is the first letter and will just be 
    # 6 * (number of repeated current letter)

    total = 0
    next_letter_jump = len(pattern) # start with len(pattern) here for the first letter
    for letter in pattern:
        letter_count = program.count(letter)
        if letter_count == 0: # if we skip a letter, the next letter in the pattern is one closer
            next_letter_jump -= 1
            continue
        # multiply by 6 because going from r->r or b->b is 6 distance, could be len(pattern) too
        letter_val = (letter_count - 1) * len(pattern) # -1 here to account for the "next letter jump"
        total = total + letter_val + next_letter_jump # accumulate distance traveled
        print(f'{letter_val}, {next_letter_jump} for {letter}')
        next_letter_jump = len(pattern) - 1 # reset the next letter jump
    return total # the plus one here accounts for the first r at the beginning

print(part_two(False))
