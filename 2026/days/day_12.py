import re
import math
from heapq import heappop, heappush
from utils.solution import Solution
from utils.direction import DIRECTIONS

class Room:
    key: str
    recursive: list[str]
    mundane: list[str]

    def __init__(self, key, recursive, mundane):
        self.key = key
        self.recursive = recursive
        self.mundane = mundane


def parse_rooms(input_data: str) -> dict[str, Room]:
    blocks = input_data.split("\n\n")
    rooms = dict()
    for i in range(0, len(blocks), 3):
        room = re.search(r"Room \"(.)\":", blocks[i])
        assert(room)
        key = room.group(1)
        recursive = blocks[i+1].splitlines()
        mundane = blocks[i+2].splitlines()
        rooms[key] = Room(key, recursive, mundane)
    return rooms


def dir_out(direction):
    match (direction):
        case "t": return (-1, 0)
        case "b": return (1, 0)
        case "l": return (0, -1)
        case "r": return (0, 1)
    return None

def dir_opp(direction):
    match (direction):
        case "t": return "b"
        case "b": return "t"
        case "l": return "r"
        case "r": return "l"
    return None


def get_doorways(rows, cols):
    return [
        ("t", 0,        cols//2),
        ("b", rows-1,   cols//2),
        ("l", rows//2,  0),
        ("r", rows//2,  cols-1)
    ]

def solve_mundane(mundane):
    rows = len(mundane)
    cols = len(mundane[0])
    connections = {}
    doorways = get_doorways(rows, cols)
    for (p, r, c) in doorways:
        assert mundane[r][c] == "."

        # bfs from this point and build a dictionary of all the points reachable
        visited = {(r, c): 0}
        queue = [(r, c)]
        while queue:
            r, c = queue.pop(0)
            for (dr, dc) in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if (nr in range(rows) 
                    and nc in range(cols)
                    and mundane[nr][nc] == '.'
                    and (nr, nc) not in visited):
                    visited[nr, nc] = visited[r, c] + 1
                    queue.append((nr, nc))

        for (p2, r2, c2) in doorways:
            connections[p, p2] = visited.get((r2, c2), None)
    return connections

# we will need to use dijkstra's to determine the shortest path from all points
def solve_recursive(recursive, connections):
    solution = {}

    rows = len(recursive)
    cols = len(recursive[0])

    doorways = get_doorways(rows, cols)

    for (d, r, c) in doorways:
        visited = {(r, c, d): 0}
        queue = [(0, r, c, d)]
        while queue:
            dist, r, c, door_entrance = heappop(queue)
            if dist > visited.get((r, c, door_entrance), math.inf): continue

            # check exits for the current room
            for door_exit in "tblr":
                if door_entrance == door_exit: continue
                room = recursive[r][c]
                steps = connections[room][door_entrance, door_exit]
                if steps == None: continue
                updated = dist + steps
                if updated < visited.get((r, c, door_exit), math.inf):
                    visited[r, c, door_exit] = updated
                    heappush(queue, (updated, r, c, door_exit))

            # check the adjacent room
            dr, dc = dir_out(door_entrance)
            nr, nc = r+dr, c+dc
            if nr in range(rows) and nc in range(cols):
                updated = dist + 1 # singular step into that room
                opp = dir_opp(door_entrance)
                # check if we have visited that cell at that direction before
                if updated < visited.get((nr, nc, opp), math.inf):
                    visited[nr, nc, opp] = updated
                    heappush(queue, (updated, nr, nc, opp))

        # get the distance of the entrance (i.e. ('l', 'r')) -> exit (i.e. (rows//2, cols-1, 'r') when d =='l')
        for (d2, r2, c2) in doorways:
            solution[d, d2] = visited.get((r2, c2, d2), None)
    
    return solution


def solve(input_data: str) -> Solution:
    rooms = parse_rooms(input_data)
    mundane_solutions = {}
    for room in rooms.values():
        mundane_solutions[room.key] = solve_mundane(room.mundane)

    solutions = mundane_solutions
    for i in range(9):
        new_solutions = {}
        for k in solutions:
            new_solutions[k] = solve_recursive(rooms[k].recursive, solutions)
        solutions = new_solutions
    part_1 = solutions['T']['l', 'r']

    return Solution(
        part_1=part_1,
        part_2=None
    )
