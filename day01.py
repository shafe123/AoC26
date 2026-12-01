from utilities import *
from collections import Counter

def part_one(is_test=True):
    data = get_lines(1, is_test)
    nums = [int(row) for row in data]
    count = Counter(nums)

    result = prod([result[0] for result in count.most_common(3)])
    return result, count.most_common(3)

# print(part_one(False))

def part_two(is_test=True):
    data = get_lines(1, is_test)
    nums = [int(row) for row in data]
    count = Counter(nums)

    result = prod([result[0] for result in count.most_common()[-3:]])
    return result, count.most_common()[-3:]

print(part_two(False))
