from abc import ABC, abstractmethod

class Solver(ABC):

    def parse_input(self, raw_input):
        return raw_input

    @abstractmethod
    def part1(self, input):
        pass

    def part2(self, input):
        return None

    def run(self, filename):

        with open(filename) as f:
            raw_input = f.readlines()

        input = self.parse_input(raw_input)

        print(f"part 1 = {self.part1(input)}, part 2 = {self.part2(input)}")