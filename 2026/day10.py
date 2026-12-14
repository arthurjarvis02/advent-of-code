from solver import Solver

class Day10Solver(Solver):

    def parse_input(self, lines):
        program = []

        for line in lines:
            line = line.rstrip().split("acc = ")[1]
            op = None
            compare_against = None

            if "if acc" in line:
                line, condition = line.split(" if acc ")
                op, compare_against = condition.split(" ")
                compare_against = int(compare_against)

            part1, _, part2 = line.split(" ")
            multiplier = 1

            if part2 == "acc":
                multiplier = -1
                part2, part1 = part1, part2

            addend = int(part2)

            program.append((multiplier, addend, op, compare_against))

        return program
    
    def invert(self, range, multiplier, addon):
        if range == []:
            return []

        offset = multiplier == -1
        return sorted([(range[0] - addon - offset) // multiplier, (range[1] - addon - offset) // multiplier])

    def split(self, range, split_point):
        start, end = range
        return [start, max(start, min(end, split_point))], [max(start, min(end, split_point)), end]

    def normalize_ranges(self, ranges):
        ranges = list(filter(lambda range: range[1] - range[0] > 0, ranges))

        if len(ranges) == 0:
            return []

        ranges.sort(key=lambda r: r[0])

        normalized_ranges = [ranges[0]]

        for r in ranges[1:]:
            if r[0] <= normalized_ranges[-1][1]:
                normalized_ranges[-1][1] = max(normalized_ranges[-1][1], r[1])
                continue

            normalized_ranges.append(r)

        return normalized_ranges

    def get_ranges_producing_ranges(self, program, transformed_ranges):

        for multiplier, addend, op, split_point in program[::-1]:
            previous_ranges = []
            order = 1

            if op == ">":
                split_point += 1
                order = -1

            for transformed_start, transformed_end in transformed_ranges:
                inverted_start, inverted_end = self.invert([transformed_start, transformed_end], multiplier, addend)

                if op is None:
                    previous_ranges.append([inverted_start, inverted_end])
                    continue

                untransformed = self.split([inverted_start, inverted_end], split_point)[::order][0]
                transformed = self.split([transformed_start, transformed_end], split_point)[::order][1]

                previous_ranges += [untransformed, transformed]

            transformed_ranges = self.normalize_ranges(previous_ranges)

        return transformed_ranges

    def part1(self, program):
        acc = 2026

        for multiplier, addend, condition_opcode, compare in program:
            if condition_opcode is None or condition_opcode == ">" and acc > compare or condition_opcode == "<" and acc < compare:
                acc *= multiplier
                acc += addend

        return acc

    def part2(self, program):
        return sum([end - start for start, end in self.get_ranges_producing_ranges(program, [[2026, 2027]])])

if __name__ == "__main__":
    Day10Solver().run("resources/day10.txt")
