from utils.solution import Solution
from utils.point import Point
from functools import cache
import math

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
        elif "is between" in line:
            (v1, v2) = line.split(" is between ")
            self.key = v1
            (v1, v2) = v2.split(" and ")
            self.p1 = v1
            self.p2 = v2
            self.operator = "between"
        elif "is" in line:
            (v1, v2) = line.split(" is ")
            self.key = v1
            (v1, v2) = v2.split(" from ")
            self.point = create_point(v1)
            self.from_node = v2
            self.operator = "from"
        else:
            print("This should not happen", line)


class Graph:
    nodes: dict[str, Node]
    p1: str
    p2: str
    to_x: str

    def __init__(self, nodes, p1, p2, to_x):
        self.nodes = nodes
        self.p1 = p1
        self.p2 = p2
        self.to_x = to_x

def create_graph(input_data: str):
    points = dict()
    nodes = dict()
    p1 = p2 = ""
    to_x = ""
    for line in input_data.splitlines():
        if "SHOVEL" in line:
            (_, v2) = line.split("is between ")
            (p1, p2) = v2.split(" and ")
        else:
            node = Node(line)
            nodes[node.key] = node
            if "from X" in line:
                print(line)
                to_x = node.key
    return Graph(nodes, p1, p2, to_x)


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
    point = get_point_between(graph.p1, graph.p2, graph)
    return f"{point.x},{point.y}"

def part_two(graph: Graph) -> int:
    print("to_x is", graph.to_x)
    node_to_x = get_point(graph.to_x, graph)
    assert node_to_x.operator == "from"
    point = node_to_x - graph.nodes[node_to_x].point
    return f"{point.x},{point.y}"

def solve(input_data: str) -> Solution:
    graph = create_graph(input_data)
    return Solution(
        part_1=part_one(graph),
        part_2=part_two(graph),
    )
