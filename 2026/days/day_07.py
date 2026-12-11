from utils.solution import Solution
from utils.point import Point
from functools import cache
import math
from z3 import *

def create_point(line: str):
    (x, y) = line.split(",")
    x = x.replace("+", "")
    y = y.replace("+", "")
    return Point(int(x), int(y))

class Node:
    key: str
    operator: str
    point: Point
    p1: str
    p2: str
    from_node: str

    def __init__(self, line: str):
        if "is at" in line:
            (v1, v2) = line.split(" is at ")
            self.key = v1
            self.point = create_point(v2)
            self.operator = "position"
            self.from_node = ""
            self.p1 = ""
            self.p2 = ""
        elif "is between" in line:
            (v1, v2) = line.split(" is between ")
            self.key = v1
            (v1, v2) = v2.split(" and ")
            self.p1 = v1
            self.p2 = v2
            self.operator = "between"
            self.from_node = ""
        elif "is" in line:
            (v1, v2) = line.split(" is ")
            self.key = v1
            (v1, v2) = v2.split(" from ")
            self.point = create_point(v1)
            self.from_node = v2
            self.operator = "from"
            self.p1 = ""
            self.p2 = ""
        else:
            print("This should not happen", line)


class Graph:
    nodes: dict[str, Node]
    instructions: list[Node]

    def __init__(self, nodes, instructions):
        self.nodes = nodes
        self.instructions = instructions

def create_graph(input_data: str):
    points = dict()
    nodes = dict()
    instructions = []
    p1 = p2 = ""
    for line in input_data.splitlines():
        node = Node(line)
        nodes[node.key] = node
        instructions.append(node)
    return Graph(nodes, instructions)


@cache
def get_point_between(a, b, graph) -> Point:
    p1 = get_point(a, graph)
    p2 = get_point(b, graph)
    x = math.ceil((p1.x + p2.x) * 0.5)
    y = math.ceil((p1.y + p2.y) * 0.5)
    return Point(x, y)


@cache
def get_point(a, graph) -> Point:
    node = graph.nodes[a]
    if node.operator == "position":
        return node.point
    elif node.operator == "between":
        return get_point_between(node.p1, node.p2, graph)
    elif node.operator == "from":
        return node.point + get_point(node.from_node, graph)
    print("This should never ever happen")
    return 0


def part_one(graph: Graph) -> int:
    shovel = graph.nodes["SHOVEL"]
    point = get_point_between(shovel.p1, shovel.p2, graph)
    return f"{point.x},{point.y}"

class Coordinate:
    key: str
    x: Real
    y: Real
    
    def __init__(self, key):
        self.key = key
        self.x = Real(f"{key}x")
        self.y = Real(f"{key}y")

def part_two(graph: Graph) -> int:
    s = Solver()
    nodes = graph.instructions
    coordinates = dict()
    for node in nodes:
        coordinates[node.key] = Coordinate(node.key)
        if node.from_node and node.from_node not in coordinates:
            coordinates[node.from_node] = Coordinate(node.from_node)
        if node.p1 and node.p1 not in coordinates:
            coordinates[node.p1] = Coordinate(node.p1)
        if node.p2 and node.p2 not in coordinates:
            coordinates[node.p2] = Coordinate(node.p2)

    for node in nodes:
        coord = coordinates[node.key]
        if node.operator == "position":
            s.add(coord.x == node.point.x)
            s.add(coord.y == node.point.y)
        elif node.operator == "between":
            a = coordinates[node.p1]
            b = coordinates[node.p2]
            s.add(coord.x == (a.x + b.x) / 2)
            s.add(coord.y == (a.y + b.y) / 2)
        elif node.operator == "from":
            a = coordinates[node.from_node]
            s.add(coord.x == a.x + node.point.x)
            s.add(coord.y == a.y + node.point.y)
        else:
            print("This should never happen")
    if s.check() == sat and "X" in coordinates:
        m = s.model()
        coord = coordinates["X"]
        x = m.eval(coord.x).as_long()
        y = m.eval(coord.y).as_long()
        return f"{x},{y}"
    else:
        print("No solution")
        return 0

def solve(input_data: str) -> Solution:
    graph = create_graph(input_data)
    return Solution(
        part_1=part_one(graph),
        part_2=part_two(graph),
    )
