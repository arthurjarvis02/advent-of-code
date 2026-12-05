from solver import Solver
import itertools

class Day04Solver(Solver):

    already_seen = []

    def parse_input(self, lines):
        return [code[1:-1] for code in lines[0].split(" ")]

    def execute_button(self, button, number):

        if button == "bksp":
            return int(str(number)[:-1] or 0)
        if button == "oct":
            return int(oct(number)[2:])
        if "->" in button:
            old, new = button.split("->")
            return int(str(number).replace(old, new))
        if "/" in button:
            return number // int(button[1:])
        if "*" in button:
            return number * int(button[1:])
        if button == "":
            return number

        return int(str(number) + str(button))

    def get_possible_numbers(self, buttons, max_buttons=None):

        possible_numbers = set([])
        start_numbers = set([0])

        round = 0

        while len(start_numbers) != 0 and (max_buttons is None or round <= max_buttons):

            next_numbers = set([])

            for start_number in start_numbers:
                for button in buttons:
                    next_number = self.execute_button(button, start_number)

                    if len(str(next_number)) > 4:
                        continue

                    next_numbers.add(next_number)

            possible_numbers |= start_numbers
            start_numbers |= next_numbers
            start_numbers -= possible_numbers

            round +=1

        return possible_numbers


    def part1(self, buttons):
        return sum(self.get_possible_numbers(buttons, max_buttons=3))
    
    def part2(self, buttons):
        return sum(self.get_possible_numbers(buttons))

if __name__ == "__main__":
    Day04Solver().run("resources/day05.txt")