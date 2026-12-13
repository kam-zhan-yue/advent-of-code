from enum import Enum
from utils.direction import UP, DOWN, LEFT, RIGHT
from utils.solution import Solution

PRINT = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

class UnionFind:
    index: int
    sets: dict
    forest: dict

    def __init__(self):
        self.index = 0
        self.sets = {}
        self.forest = {}

    def make(self, val):
        if val not in self.forest:
            self.forest[val] = self.index
            self.sets[self.index] = {val}
            self.index += 1
            return self.forest[val]
        return -1

    def add(self, a, val):
        self.forest[val] = a
        self.sets[a].add(val)

    def find(self, val):
        if val in self.forest:
            return self.forest[val]
        return -1

    def union(self, a, b):
        pass




class Connection(Enum):
    CONNECTOR = 1
    BLOCKED = 2
    EMPTY = 3


class Data:
    raw: str
    grid: list[list[str]]

    def __init__(self, input_str: str):
        self.raw = input_str
        self.grid = []
        lines = input_str.splitlines()
        for i in range(len(lines)):
            self.grid.append([])
            for j in range(len(lines[i])):
                self.grid[i].append(lines[i][j])


def get_connection(grid, row, col, i, j):
    rows = len(grid)
    cols = len(grid[0])
    r = row + i
    c = col + j
    # check out of bounds
    if r < 0 or r >= rows: return Connection.BLOCKED
    if c < 0 or c >= cols: return Connection.BLOCKED
    if grid[r][c] == '.': return Connection.EMPTY
    direction = (i, j)
    if direction == UP and grid[r][c] in ['7','|','F']:
        return Connection.CONNECTOR
    elif direction == DOWN and grid[r][c] in ['J','|','L']:
        return Connection.CONNECTOR
    elif direction == LEFT and grid[r][c] in ['-','L','F']:
        return Connection.CONNECTOR
    elif direction == RIGHT and grid[r][c] in ['-','J','7']:
        return Connection.CONNECTOR
    return Connection.BLOCKED

def is_empty(grid, row, col, i, j):
    rows = len(grid)
    cols = len(grid[0])
    r = row + i
    c = col + j
    # check out of bounds
    if r < 0 or r >= rows: return False
    if c < 0 or c >= cols: return False
    return grid[r][c] == '.'


def get_connector(up, down, left, right):
    if (up == down == Connection.CONNECTOR) or (left == right == Connection.BLOCKED):
        return '|'
    if (up == left == Connection.CONNECTOR) or (down == right == Connection.BLOCKED):
        return 'J'
    if (up == right == Connection.CONNECTOR) or (down == left == Connection.BLOCKED):
        return 'L'
    if (left == right == Connection.CONNECTOR) or (up == down == Connection.BLOCKED):
        return '-'
    if (left == down == Connection.CONNECTOR) or (up == right == Connection.BLOCKED):
        return '7'
    if (right == down == Connection.CONNECTOR) or (up == left == Connection.BLOCKED):
        return 'F'
    return '.'


def try_add_grid(grid, row, col) -> bool:
    c = grid[row][col]
    if c != '.': return False
    up = get_connection(grid, row, col, -1, 0)
    down = get_connection(grid, row, col, 1, 0)
    left = get_connection(grid, row, col, 0, -1)
    right = get_connection(grid, row, col, 0, 1)
    grid[row][col] = get_connector(up, down, left, right)
    return grid[row][col] != '.'

def calculate_grid(grid) -> int:
    rows = len(grid)
    cols = len(grid[0])
    microseconds = 0
    for row in range(rows):
        for col in range(cols):
            c = grid[row][col]
            if c not in PRINT: continue
            microseconds += PRINT[c] * (1 + row + 1000 * col)
    return microseconds

def print_grid(grid):
    for line in grid:
        print("".join([c for c in line]))

def repair_grid(grid):
    # loop over until we can't add anymore
    grid = grid.copy()
    rows = len(grid)
    cols = len(grid[0])

    # add to grid
    while True:
        added = False
        for row in range(rows):
            for col in range(cols):
                if try_add_grid(grid, row, col):
                    added = True
        if not added:
            break
    return grid



ADJACENCIES = {
    '|': [UP, DOWN],
    '-': [LEFT, RIGHT],
    'F': [DOWN, RIGHT],
    '7': [DOWN, LEFT],
    'L': [UP, RIGHT],
    'J': [UP, LEFT],
}


def fill_grid(grid):
    # parse the grid and make the union-find data structure of segments
    union_find = UnionFind()
    rows, cols = len(grid), len(grid[0])
    for row in range(rows):
        for col in range(cols):
            point = grid[row][col]
            if point in '.#': continue
            if union_find.find((row, col)) != -1: continue

            # bfs to init the union find
            set_index = union_find.make((row, col))
            queue = [(row, col)]
            while queue:
                (r, c) = queue.pop(0)
                for (dr, dc) in ADJACENCIES[grid[r][c]]:
                    nr, nc = r + dr, c + dc
                    if nr not in range(rows) or nc not in range(cols): continue
                    if grid[nr][nc] in '.#': continue
                    if union_find.find((nr, nc)) != -1: continue
                    union_find.add(set_index, (nr, nc))
                    queue.append((nr, nc))

    # print_union_find(grid, union_find)

    # go through the grid and keep adding if they don't make a self loop
    i = 0
    while True and i < 1:
        i += 1
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != '.': continue
                up = get_connection(grid, row, col, -1, 0)
                down = get_connection(grid, row, col, 1, 0)
                left = get_connection(grid, row, col, 0, -1)
                right = get_connection(grid, row, col, 0, 1)

                possible_connectors = set()
                if up == Connection.CONNECTOR:
                    possible_connectors.update("|LJ")
                if down == Connection.CONNECTOR:
                    possible_connectors.update("|F7")
                if left == Connection.CONNECTOR:
                    possible_connectors.update("J-7")
                if right == Connection.CONNECTOR:
                    possible_connectors.update("F-L")

                for connector in possible_connectors:
                    sets = set()
                    can_add = True
                    for (dr, dc) in ADJACENCIES[connector]:
                        nr, nc = row + dr, col + dc
                        if nr not in range(rows) or nc not in range(cols): continue
                        if grid[nr][nc] in ".#": continue
                        set_index = union_find.find((nr, nc))
                        if set_index == -1: continue
                        if not sets:
                            sets.add(set_index)
                        elif set_index in sets:
                            can_add = False
                        else:
                            sets.add(set_index)
                    if can_add:
                        grid[row][col] = connector
                        union_find.add(set_index, (row, col))
                        break

    return grid


def print_union_find(grid, union_find):
    output = ""
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            index = union_find.find((row, col))
            output += str(index) if index != -1 else grid[row][col]
        output += "\n"
    print(output)


def part_one(grid) -> int:
    grid = repair_grid(grid)
    return calculate_grid(grid)


def part_two(grid) -> int:
    grid = repair_grid(grid)
    grid = fill_grid(grid)
    print_grid(grid)
    return calculate_grid(grid)

def solve(input_data: str) -> Solution:
    data = Data(input_data)
    grid = repair_grid(data.grid)
    return Solution(
        part_1=part_one(grid),
        part_2=part_two(grid),
    )
