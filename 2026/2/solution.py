from collections import Counter

SEQ = "roygbv"

def step_len(start, end):

    d = SEQ.index(end) - SEQ.index(start)
    if d <= 0:
        return d + len(SEQ)
    return d

assert step_len("r", "y") == 2
assert step_len("b", "y") == 4

def part_1(program: str) -> int:
    current_letter = "r"
    dist = 0
    for step in program:
        dist += step_len(current_letter, step)
        current_letter = step
    return dist

assert part_1("roygbv") == 11

def part_2(program: str) -> int:
    letters = Counter(program)
    new_program = ""
    for letter in "rvbgyo":
        new_program += letter * letters[letter]
    
    return part_1(new_program)

assert part_2("vrvbvg") == 33
assert part_2("groovyyoyo") == 55
assert part_2("roygbvroygbvroygbv") == 103

with open("input.txt") as ifp:
    program = ifp.read()

print(f"part 1: {part_1(program)}")
print(f"part 2: {part_2(program)}")
