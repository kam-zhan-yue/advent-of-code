from utils.solution import Solution
from utils.grid import Cell, Grid
from utils.direction import DIRECTIONS
from collections import deque
from queue import PriorityQueue
from heapq import heappop, heappush
import itertools
import math

class Region:
    robots: list[Cell]
    open_cells: list[Cell]
    shelters: set[tuple[int, int]]
    grid: Grid
    
    def __init__(self, lines):
        grid = Grid(lines)
        self.shelters = set()
        self.open_cells = []
        self.robots = []
        for row in range(grid.rows):
            for col in range(grid.cols):
                if grid.cells[row][col] == "@":
                    self.robots.append(Cell(row, col))
                    self.open_cells.append(Cell(row, col))
                elif grid.cells[row][col] != "#":
                    self.open_cells.append(Cell(row, col))
                    if grid.cells[row][col] == "S":
                        self.shelters.add((row, col))
        self.grid = grid

    def bfs(self):
        distances = {}
        q = deque()

        for shelter in self.shelters:
            distances[shelter] = 0
            q.append(shelter)

        while q:
            pos = q.popleft()
            row, col = pos

            for dr, dc in DIRECTIONS:
                nxt = (row + dr, col + dc)

                if nxt not in distances and self.grid.at(Cell(*nxt)) != "#":
                    distances[nxt] = distances[pos] + 1
                    q.append(nxt)
        return distances

    def get_robot_distances(self):
        distances = self.bfs()
        return sum([distances[r.key()] for r in self.robots])

    def broadcast(self):
        distances = self.bfs()
        h = lambda bots: max(distances[b.key()] for b in bots)

        counter = itertools.count()
        start = tuple(self.robots)
        q = [(h(start), next(counter), 0, start)]
        seen = set()

        while q:
            _, _, g, bots = heappop(q)

            if bots in seen:
                continue
            seen.add(bots)

            if h(bots) == 0:
                return g

            for d in DIRECTIONS:
                nxt = tuple(
                    n if self.grid.is_valid(n.row, n.col) and self.grid.at(n) != "#"
                    else b
                    for b in bots
                    for n in [b.at(d)]
                )

                if nxt not in seen:
                    cost = g + 1
                    heappush(q, (cost + h(nxt), next(counter), cost, nxt))
        return -1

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
        res *= region.get_robot_distances()
    return res

def part_two(regions: list[Region]) -> int:
    res = 1
    for region in regions:
        res *= region.broadcast()
    return res


def solve(input_data: str) -> Solution:
    regions = get_regions(input_data)
    return Solution(
        part_1=part_one(regions),
        part_2=part_two(regions),
    )
