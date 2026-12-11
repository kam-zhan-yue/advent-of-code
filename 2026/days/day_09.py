from utils.solution import Solution

DIRECTIONS = [
    (1, 0),
    (-1, 0),
    (0, 1),
    (0, -1),
]

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)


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


def can_connect(grid, row, col, i, j):
    rows = len(grid)
    cols = len(grid[0])
    r = row + i
    c = col + j
    # check out of bounds
    if r < 0 or r >= rows: return False
    if c < 0 or c >= cols: return False
    direction = (i, j)
    if direction == UP and grid[r][c] in ['7','|','F','.']:
        return True
    elif direction == DOWN and grid[r][c] in ['J','|','L','.']:
        return True
    elif direction == LEFT and grid[r][c] in ['-','L','F','.']:
        return True
    elif direction == RIGHT and grid[r][c] in ['-','J','7','.']:
        return True
    return False

def get_connector(up, down, left, right):
    s = up + down + left + right
    if s != 2: return '.'
    if up and down:
        return '|'
    if up and left:
        return 'J'
    if up and right:
        return 'L'
    if left and right:
        return '-'
    if left and down:
        return '7'
    if right and down:
        return 'F'
    return '.'

def try_add_grid(grid, row, col) -> bool:
    c = grid[row][col]
    if c != '.': return False
    up = can_connect(grid, row, col, -1, 0)
    down = can_connect(grid, row, col, 1, 0)
    left = can_connect(grid, row, col, 0, -1)
    right = can_connect(grid, row, col, 0, 1)
    print(up, down, left, right)
    grid[row][col] = get_connector(up, down, left, right)
    return grid[row][col] != '.'

def calculate_grid(grid) -> int:
    return 0

def print_grid(grid):
    for line in grid:
        print("".join([c for c in line]))

def part_one(data) -> int:
    # loop over until we can't add anymore
    grid = data.grid
    rows = len(grid)
    cols = len(grid[0])

    # add to grid
    added = False
    i = 0
    # while not added or i > 10000:
    #     for row in range(rows):
    #         for col in range(cols):
    #             if try_add_grid(grid, row, col):
    #                 added = True

    try_add_grid(grid, 0, 0)
    try_add_grid(grid, 0, 1)
    print_grid(grid)
    return calculate_grid(grid)

def part_two(data) -> int:
    return 2

def solve(input_data: str) -> Solution:
    data = Data(input_data)
    return Solution(
        part_1=part_one(data),
        part_2=part_two(data),
    )
