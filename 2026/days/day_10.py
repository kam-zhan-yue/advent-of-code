from utils.solution import Solution
from utils.grid import Cell, Grid
from utils.direction import DIRECTIONS
import math

class Problem:
    grid: Grid
    robot: Cell
    nodes: list[Cell]
    steps: int
    solved: bool
    dist: dict[tuple[int, int], int]
    queue: list[Cell] # make this into a priority queue

    def __init__(self, grid, robot, nodes):
        self.grid = grid
        self.robot = robot
        self.nodes = nodes
        self.steps = 0
        self.solved = False
        self.queue = []
        self.dist = dict()
        self.dist[robot.key()] = 0

        self.queue.append(robot)
        for node in self.nodes:
            self.dist[node.key()] = math.inf
            self.queue.append(node)


    def get_min_node(self):
        min_val = math.inf
        min_node = self.queue[0]
        for node in self.queue:
            val = self.dist[node.key()]
            if val < min_val:
                min_val = val
                min_node = node
        return min_node


    def get_node(self, row, col):
        if not self.grid.is_valid(row, col):
            return "?"
        return self.grid[row][col]


    def solve(self):
        i = 0
        source = None
        while self.queue and i < 10000:
            i += 1
            min_node = self.get_min_node()
            # print(f"Checking {min_node}")
            if self.grid.at(min_node) == "S":
                source = min_node
                break

            self.queue.remove(min_node)

            dist_to_node = self.dist[min_node.key()]

            for direction in DIRECTIONS:
                node = min_node.at(direction)
                if self.grid.at(node) in ".S":
                    alt = dist_to_node + 1
                    if alt < self.dist[node.key()]:
                        self.dist[node.key()] = alt
        if source:
            # print(f"Found {self.dist[source.key()]}")
            return self.dist[source.key()]
        else:
            print("Failed. This should never happen")
            return 1


class Region:
    problems: list[Problem]
    
    def __init__(self, lines):
        grid = Grid(lines)
        self.problems = []
        robots = []
        nodes = []
        for row in range(grid.rows):
            for col in range(grid.cols):
                if grid.cells[row][col] == "@":
                    robots.append(Cell(row, col))
                elif grid.cells[row][col] != "#":
                    nodes.append(Cell(row, col))

        for robot in robots:
            self.problems.append(Problem(grid, robot, nodes))

    def solve(self):
        res = 0
        for problem in self.problems:
            res += problem.solve()
        return res


def get_regions(input_data: str) -> list[Region]:
    data = []
    lines = []
    regions = input_data.split("\n\n")
    for region in regions:
        data.append(Region(region.splitlines()))
    return data


def solve_region(region: Region) -> int:
    return region.solve()


def part_one(regions: list[Region]) -> int:
    res = 1
    for region in regions:
        res *= solve_region(region)
    return res

def part_two(input_data: str) -> int:
    return 2


def solve(input_data: str) -> Solution:
    regions = get_regions(input_data)
    return Solution(
        part_1=part_one(regions),
        part_2=part_two(input_data),
    )
