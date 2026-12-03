from solver import Solver

class Day02Solver(Solver):

    waypoints = list("roygbv")

    def __init__(self, start_position = 'r'):
        self.start_index = self.waypoints.index(start_position)
        super().__init__()

    def positions_to_waypoint_indices(self, positions):
        return [self.waypoints.index(pos) for pos in positions]

    def parse_input(self, lines):
        return self.positions_to_waypoint_indices(lines[0])

    def part1(self, indices):

        current_index = self.start_index
        total_steps = 0

        for next_index in indices:
            total_steps += ((next_index - current_index) % len(self.waypoints)) or len(self.waypoints)
            current_index = next_index

        return total_steps

    def part2(self, program):

        best_order = self.positions_to_waypoint_indices([self.waypoints[0]] + self.waypoints[-1:0:-1])
        reordered_program = sum([[pos] * program.count(pos) for pos in best_order], [])

        return self.part1(reordered_program)

if __name__ == "__main__":
    Day02Solver().run("resources/day02.txt")