class Cell:
    row: int
    col: int

    def __init__(self, row, col):
        self.row = row
        self.col = col

    def at(self, direction: tuple[int, int]):
        row, col = direction
        return Cell(self.row + row, self.col + col)

    def key(self) -> tuple[int, int]:
        return (self.row, self.col)

    def __str__(self):
        return f"({self.row},{self.col})"
    
    def __eq__(self, other):
        if not isinstance(other, Cell):
            return NotImplemented
        return self.row == other.row and self.col == other.col

    def __hash__(self):
        return hash((self.row, self.col))


class Grid:
    cells: list[list[str]]
    rows: int
    cols: int

    def __init__(self, raw: list[list[str]]):
        self.cells = raw
        self.rows = len(self.cells)
        self.cols = len(self.cells[0])

    def is_valid(self, row, col):
        return row >= 0 and row < self.rows and col >= 0 and col < self.cols

    def at(self, cell: Cell):
        return self.cells[cell.row][cell.col]
