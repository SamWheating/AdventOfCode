from math import ceil
from sys import argv

def build_pattern(barcode: str) -> str:
    """return the shortest viable pattern which can be looped to match the input barcode"""

    for size in range(1, len(barcode) + 1):
        pattern = list(barcode[:size])
        valid = True
        for offset in range(ceil(len(barcode) / size)):
            placement = barcode[offset * size : (offset + 1) * size]
            for i in range(len(pattern)):
                if i >= len(placement):
                    continue
                if placement[i] == "?":
                    continue
                if pattern[i] == "?":
                    pattern[i] = placement[i]
                    continue
                if pattern[i] == placement[i]:
                    continue
                valid = False
                break
            if not valid:
                break
        if valid:
            return "".join(pattern)

    raise Exception(f"barcode {barcode} has no pattern?")


assert build_pattern("abcde") == "abcde"
assert build_pattern("r??r") == "r"
assert build_pattern("ba??") == "ba"
assert len(build_pattern("??bg?v??")) == 4
assert build_pattern("rgbrgbrgbr") == "rgb"


def part1(lines):
    total = 0
    for line in lines:
        total += len(build_pattern(line))
    return total


def part2(lines):

    barcode = "".join(lines)
    return len(build_pattern(barcode))


if __name__ == "__main__":
    INPUTFILE = "input.txt"
    if len(argv) > 1:
        if argv[1] in ("--test", "-t"):
            print("----- TEST MODE -----")
            INPUTFILE = "sample_input.txt"

    with open(INPUTFILE) as ifile:
        lines = ifile.read().splitlines()

    print(f"Part 1: {part1(lines)}")
    print(f"Part 2: {part2(lines)}")
