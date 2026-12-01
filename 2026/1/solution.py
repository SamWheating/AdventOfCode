from collections import Counter
from functools import reduce

def part_1(nums: list[int]) -> int:
    return reduce(lambda x, y: x * y[0], Counter(nums).most_common()[:3], 1)

def part_2(nums: list[int]) -> int:
    return reduce(lambda x, y: x * y[0], Counter(nums).most_common()[-3:], 1)

assert part_1([1,2,2,3,3,3,4,4,4,4]) == 24
assert part_2([1,2,2,3,3,3,4,4,4,4]) == 6

with open("input.txt") as ifp:
    nums = [int(l) for l in ifp.readlines()]

print(f"part 1: {part_1(nums)}")
print(f"part 2: {part_2(nums)}")
