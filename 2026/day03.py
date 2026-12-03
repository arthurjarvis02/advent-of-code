from solver import Solver

class Day03Solver(Solver):

    def parse_input(self, lines):
        return [[char == "#" for char in line] for line in lines]

    def part1(self, grid):

        total = 0

        for y, row in enumerate(grid):
            for x, point in enumerate(row):

                if not point:
                    continue

                for d in range(1, min(len(grid) - y, len(row) - x)):

                    if grid[y+d][x] and grid[y+d][x+d] and grid[y][x+d]:
                        total += 1

        return total

    def part2(self, grid):

        total = 0

        for y, row in enumerate(grid):
            for x, point in enumerate(row):

                if not point:
                    continue

                for d in range(1, min(len(grid) - y, len(row) - x)):
                    for offset in range(0, min(x+1, len(grid) - y - d)):

                        if grid[y + d][x - offset] and grid[y + d + offset][x + d - offset] and grid[y + offset][x + d]:
                            total += 1

        return total

if __name__ == "__main__":
    Day03Solver().run("resources/day03.txt")