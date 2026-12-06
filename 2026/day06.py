from solver import Solver
import numpy as np

class Day06Solver(Solver):
    
    def parse_input(self, lines):

        graph = {}

        for line in lines:
            v, E = line.rstrip().split("-")
            v = int(v)
            E = [int(e) for e in E.split(",")]

            graph[v] = graph.get(v, set()) | set(E)
            for e in E:
                graph[e] = graph.get(e, set()) | {v}

        return graph

    def remove_outer(self, graph):
        
        to_remove = [v for v, E in graph.items() if len(E) < 4]

        return {v: [e for e in E if e not in to_remove] for v, E in graph.items() if v not in to_remove}

    def build_grid(self, graph):

        side_length = int(len(graph)**0.5)
        grid = np.zeros((side_length, side_length), dtype=np.int16)
        V_remaining = set(graph.keys())

        for y in range(0, side_length):
            for x in range(0, side_length):

                required_edges = 4 - (x in [0, side_length - 1]) - (y in [0, side_length - 1])

                possibilities = set(filter(lambda v: len(graph[v]) == required_edges, V_remaining))

                if x > 0:
                    possibilities &= set(graph[int(grid[x-1, y])])

                if y > 0:
                    possibilities &= set(graph[int(grid[x, y-1])])

                choice = possibilities.pop()

                grid[x, y] = choice
                V_remaining.remove(choice)

        return grid

    def get_transformation(self, target_vectors, actual_vectors):

        transformation_results = {
            lambda arr: arr: lambda x, y: (x, y),
            np.rot90: lambda x, y: (-y, x),
            lambda arr: np.rot90(arr, 2): lambda x, y: (-x, -y),
            lambda arr: np.rot90(arr, 3): lambda x, y: (y, -x),
            np.fliplr: lambda x, y: (x, -y),
            np.flipud: lambda x, y: (-x, y),
            np.transpose: lambda x, y: (y, x),
            lambda arr: np.rot90(np.transpose(arr), 2): lambda x, y: (-y, -x)
        }

        for fn, fn_result in transformation_results.items():
            if all([fn_result(x, y) == (x_target, y_target) for (x_target, y_target), (x, y) in zip(target_vectors, actual_vectors)]):
                return fn

    def part1(self, graph):

        while len(graph) > 1:
            graph = self.remove_outer(graph)

        return list(graph.keys())[0]

    def part2(self, graph):

        grid = self.build_grid(graph)

        required_locations = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }

        (x0, y0) = np.argwhere(grid == list(required_locations.keys())[0])[0]
        actual_vectors = [(int(x1 - x0), int(y1 - y0)) for (x1, y1) in [np.argwhere(grid == value)[0] for value in list(required_locations.keys())[1:]]]

        (x0_target, y0_target) = list(required_locations.values())[0]
        target_vectors = [(x1_target - x0_target, y1_target - y0_target) for (x1_target, y1_target) in list(required_locations.values())[1:]]

        transformation = self.get_transformation(target_vectors, actual_vectors)
        grid = transformation(grid)

        return np.argwhere(grid == 2026)[0] + (x0_target, y0_target) - np.argwhere(grid == list(required_locations.keys())[0])[0]

if __name__ == "__main__":
    Day06Solver().run("resources/day06.txt")