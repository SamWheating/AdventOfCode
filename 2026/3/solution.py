from sys import argv
from dataclasses import dataclass
from typing import List, Dict, Set, Tuple, Any
import re



def count_squares(board: List[str], rotate: bool = False) -> int:
    """
    for each tree:
        treat it as the "anchor" point (A) for a set of possible squares defined as 4 tuples like so:
        
        A B
        D C

        enumerate all possible squares from there:
         - every size of square
         - every possible rotation (between 0 and 90 degrees clockwise) of each size (if needed)

        since we know that A is pinned to a tree, we only need to evaluate points B,C,D

    every square is represented as the top/leftmost point and a rotation,
    such that every possible square only has one valid representation.    
    """

    squares = 0

    max_y, max_x = len(board), len(board[0])

    trees: Set[Tuple[int,int]] = set()
    for y in range(max_y):
        for x in range(max_x):
            if board[y][x] == "#":
                trees.add((y,x))

    for tree in trees:
        max_size = max(max_y - tree[0], max_x - tree[1])
        for size in range(1, max_size):
            targets = [
                (tree[0], tree[1]+size,), (tree[0]+size, tree[1]+size), (tree[0]+size, tree[1])
            ]
            # a square of side length N has N rotated variants per 90 degrees
            for rot in range(0, size if rotate else 1):
                new_targets = [
                    (targets[0][0] + rot, targets[0][1] - rot),
                    (targets[1][0], targets[1][1] - 2*rot),
                    (targets[2][0] - rot, targets[2][1] - rot)
                ]
                if all([t in trees for t in new_targets]):
                    squares += 1

    return squares


if __name__ == "__main__":

    INPUTFILE = "input.txt"
    if len(argv) > 1:
        if argv[1] in ("--test", "-t"):
            print("----- TEST MODE -----")
            INPUTFILE = "sample_input.txt"

    with open(INPUTFILE) as ifile:
        lines = ifile.read().splitlines()
    
    print(f"Part 1: {count_squares(lines, rotate=False)}")
    print(f"Part 2: {count_squares(lines, rotate=True)}")
