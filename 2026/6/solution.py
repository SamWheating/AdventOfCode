from collections import defaultdict
from sys import argv

# adjacency matrix: {ID: [all connected IDs]}
type Connections = dict[int, set[int]]

class Grid:

    def __init__(self, connections: Connections):
        # Given: the grid is a square so width == height == sqrt(total_points)
        self.width = int(len(connections)**0.5)
        self.grid = [[-1]*self.width for _ in range(self.width)]

        # now resolve the grid based on the connections provided
        corners = [v for v in connections if len(connections[v]) == 2]
        self.grid[0][0] = corners[0]

        # track which points have already been included in the grid
        used = {corners[0]}

        for y in range(self.width):
            for x in range(self.width):
                if y == 0 and x == 0:
                    continue
                # find the four neighbours
                conns = []
                if y > 0:
                    conns.append(self.grid[y-1][x])
                if x > 0:
                    conns.append(self.grid[y][x-1])
                if x < self.width-1:
                    conns.append(self.grid[y][x+1])
                if y < self.width-1:
                    conns.append(self.grid[y+1][x])
                
                # how many total connections does the light in question have?
                # i.e is it an edge, corner or middle piece?
                n_conns = len(conns)

                # which ones do we know for sure?
                known_conns = [v for v in conns if v != -1]

                # there should only be a single point which matches this profile
                for v in connections:
                    if v in used:
                        continue
                    if len(connections[v]) != n_conns:
                        continue
                    if not all(a in connections[v] for a in known_conns):
                        continue

                    used.add(v)
                    self.grid[y][x] = v
                    break
                else:
                    raise Exception(f"didn't find expected light for {y, x}")

    def __str__(self) -> str:
        return "\n".join([",".join([str(i) for i in r]) for r in self.grid])

    def index(self, val: int) -> tuple[int, int]:
        """return the y,x coordinate for a given point"""
        for y in range(self.width):
            for x in range(self.width):
                if self.grid[y][x] == val:
                    return (y,x)
        raise KeyError(f"Value {val} not in grid")

    def flip_vertical(self):
        new_grid = [[0 for _ in range(self.width)] for _ in range(self.width)]
        for y in range(self.width):
            for x in range(self.width):
                new_grid[self.width-1-y][x] = self.grid[y][x]
        self.grid = new_grid

    def flip_horizontal(self):
        for y in range(self.width):
            self.grid[y] = self.grid[y][::-1]
        
    def rotate(self):
        # rotate 90deg CW
        new_grid = [[0 for _ in range(self.width)] for _ in range(self.width)]
        for y in range(self.width):
            for x in range(self.width):
                # 2, 3 goes to 3, y-2
                new_grid[x][self.width-1-y] = self.grid[y][x]
                
        self.grid = new_grid

    @property
    def fingerprint(self):
        # two vectors can completely describe the orientation of the grid
        # w.r.t mirroring and rotation
        # index(2) - index(1), index(3) - index(1)
        a, b, c = self.index(1), self.index(2), self.index(3)
        return (b[0]-a[0], b[1]-a[1]), (c[0]-a[0], c[1]-a[1])


def part1(connections: Connections) -> int:

    g = Grid(connections)
    return g.grid[g.width//2][g.width//2]

def part2(lines):

    """
    The light with ID 1 goes at coordinates 47,30.
    The light with ID 2 goes at coordinates 29,59.
    The light with ID 3 goes at coordinates 56,35

    using the fingerprint described above, calculate the desired fingerprint
    """

    # this just comes from the question:
    target_fingerprint = (29-47,59-30),(56-47,35-30)
    g = Grid(connections)

    # try every combination of rotate + flip and see if we can get expected fingerprint
    # TODO maybe this is repeating some states?
    for _ in range(4):
        g.rotate()
        if g.fingerprint == target_fingerprint:
            break
        g.flip_horizontal()
        if g.fingerprint == target_fingerprint:
            break
        g.flip_horizontal() # undo
        g.flip_vertical()
        if g.fingerprint == target_fingerprint: 
            break
        g.flip_vertical() # undo
    else:
        raise Exception("unable to orient grid?")

    # now that the orientation is sorted, adjust for translation based on a provided anchor point:
    y_offset = 47 - g.index(1)[0]
    x_offset = 30 - g.index(1)[1]

    relative_coord = g.index(2026)
    return relative_coord[0] + y_offset, relative_coord[1] + x_offset
    

if __name__ == "__main__":

    INPUTFILE = "input.txt"
    if len(argv) > 1 and argv[1] in ("--test", "-t"):
            print("----- TEST MODE -----")
            INPUTFILE = "sample_input.txt"

    with open(INPUTFILE) as ifile:
        lines = ifile.read().splitlines()

    connections = defaultdict(set) 
    # turn the input into an adjacency matrix
    for line in lines:
        a = int(line[:line.index("-")])
        for b in line[line.index("-")+1:].split(","):
            connections[a].add(int(b))
            connections[int(b)].add(a)
    
    print(f"Part 1: {part1(connections)}")
    print(f"Part 2: {part2(lines)}")
