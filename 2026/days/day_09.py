from utils.solution import Solution
from enum import Enum

PRINT = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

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

def try_add_grid(grid, row, col, debug = False) -> bool:
    c = grid[row][col]
    if c != '.': return False
    up = get_connection(grid, row, col, -1, 0)
    down = get_connection(grid, row, col, 1, 0)
    left = get_connection(grid, row, col, 0, -1)
    right = get_connection(grid, row, col, 0, 1)
    grid[row][col] = get_connector(up, down, left, right)
    if debug:
        print(grid[row][col])
        print(up, down, left, right)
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
    rows = len(grid)
    cols = len(grid[0])

    # add to grid
    i = 0
    while True or i < 10000:
        added = False
        i += 1
        for row in range(rows):
            for col in range(cols):
                if try_add_grid(grid, row, col):
                    added = True
        if not added:
            break
    return grid


def part_one(grid) -> int:
    return calculate_grid(grid)


def fill_grid(grid, i, j):
    c = grid[i][j]
    # if c == "F":
    return grid


def part_two(grid) -> int:
    grid = fill_grid(grid, 0, 0)
    return calculate_grid(grid)

def solve(input_data: str) -> Solution:
    data = Data(input_data)
    grid = repair_grid(data.grid)
    return Solution(
        part_1=part_one(grid),
        part_2=part_two(grid),
    )
