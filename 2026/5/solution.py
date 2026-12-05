from sys import argv

class Button:

    def __init__(self, cmd: str):

        cmd = cmd.strip("[]")
        
        if "->" in cmd:
            a, b = cmd.split("->")
            self.apply = lambda val: int(str(val).replace(a, b)) 
        
        elif "/" in cmd:
            a = int(cmd[1:])
            self.apply = lambda val: val // a

        elif "*" in cmd:
            a = int(cmd[1:])
            self.apply = lambda val: val * a

        elif cmd == "oct":
            self.apply = lambda val: int(oct(val)[2:])

        elif cmd == "bksp":
            self.apply = lambda val: val // 10

        elif cmd.isdigit():
            self.apply = lambda val: 10 * val + int(cmd)
        
    def press(self, val):
        new_val = self.apply(val)
        return new_val if new_val < 10000 else val
        
assert Button("1->2").press(1321) == 2322
assert Button("/4").press(90) == 22
assert Button("*7").press(11) == 77
assert Button("oct").press(123) == 173
assert Button("bksp").press(123) == 12
assert Button("4").press(123) == 1234

def part1(buttons: list[Button]):

    values = {0}
    for i in range(3):
        next_values: set[int] = set()
        for v in values:
            for b in buttons:
                next_values.add(b.press(v))

        values = next_values
    
    return sum(list(values))

def part2(buttons: list[Button]):

    values = {0}
    while True:
        next_values: set[int] = set()
        for v in values:
            for b in buttons:
                next_values.add(b.press(v))

        if values == next_values: break
        values = next_values
    
    return sum(list(values))

if __name__ == "__main__":

    INPUTFILE = "input.txt"
    if len(argv) > 1 and argv[1] in ("--test", "-t"):
        print("----- TEST MODE -----")
        INPUTFILE = "sample_input.txt"

    with open(INPUTFILE) as ifile:
        lines = ifile.read().splitlines()

    buttons: list[Button] = []
    for b in lines[0].split(" "):
        buttons.append(Button(b))

    print(f"Part 1: {part1(buttons)}")
    print(f"Part 2: {part2(buttons)}")
