from solver import Solver
import numpy as np

class Day07Solver(Solver):

    def parse_input(self, lines):

        variables = len(set([word for line in lines for word in line.rstrip().split(" ") if word.isupper()]))

        A = np.zeros([len(lines), variables])
        b = np.zeros([len(lines), 2])

        points = {}

        def index(point):
            points[point] = True
            return list(points.keys()).index(point)

        for row, line in enumerate(lines):
            point, description = line.rstrip().split(" is ")
            i = index(point)

            if "between" in description:
                point1, point2 = description.split("between ")[1].split(" and ")
                i1, i2 = index(point1), index(point2)

                A[row, i] = -1
                A[row, i1] = 0.5
                A[row, i2] = 0.5
                continue

            if "from" in description:
                offset, point1 = description.split(" from ")
                i1 = index(point1)
                x_offset, y_offset = offset.replace("+", "").split(",")

                A[row, i] = 1
                A[row, i1] = -1
                b[row] = np.array([int(x_offset), int(y_offset)])

                continue

            x, y = description.split(" ")[-1].split(",")
            A[row, i] = 1
            b[row] = np.array([int(x), int(y)])

        return A, b, list(points.keys())

    def part1(self, input):

        A, b, points = input

        x = np.linalg.lstsq(A, b)[0]
        return x[points.index("SHOVEL")]

    def part2(self, input):

        A, b, points = input

        x = np.linalg.lstsq(A, b)[0]
        return x[points.index("X")]

if __name__ == "__main__":
    Day07Solver().run("resources/day07.txt")
