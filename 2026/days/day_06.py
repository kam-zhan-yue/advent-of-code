from utils.solution import Solution
from collections import defaultdict

class Graph:
    nodes: dict[str, list[str]]
    corners: list[str]
    distances: dict[str, dict[str, int]]

    def __init__(self, input_data: str):
        self.nodes = defaultdict(list[str])
        self.corners = []
        self.distances = {}
        for line in input_data.splitlines():
            [v1, v2] = [v for v in line.split('-')]
            vals = [v for v in v2.split(',')]
            for val in vals:
                self.nodes[v1].append(val)
                self.nodes[val].append(v1)

        for k in self.nodes:
            if len(self.nodes[k]) == 2:
                self.corners.append(k)

        for c in self.corners:
            self.distances[c] = self.distances_from(c)

    def distances_from(self, node: str) -> dict[str, int]:
        distances = {node: 0}
        visited = {node}
        queue = [(node, 0)]
        while queue:
            (v, distance) = queue.pop(0)
            for e in self.nodes[v]:
                if e in visited: continue
                distances[e] = distance + 1
                queue.append((e, distance + 1))
                visited.add(e)

        return distances


def part_one(graph) -> int:
    for n in graph.nodes:
        if len(set([graph.distances[d][n] for d in graph.distances])) == 1:
            return int(n)
    return -1

def part_two(graph) -> int:
    # get two adjacent corners (c1, c2)
    c1 = graph.corners[1]
    c2, c3 = graph.corners[2], graph.corners[3]
    c2 = c2 if graph.distances[c1][c2] <= graph.distances[c1][c3] else c3

    # c1 is now (0,0) and c2 is (s, 0)
    side = graph.distances[c1][c2]
    max_len = side * 2 + 1
    g1 = [[0 for _ in range(max_len)] for _ in range(max_len)]

    # print(f"Corners: {" ".join([c for c in graph.corners])}")

    for node in graph.nodes:
        d1 = graph.distances[c1][node]
        d2 = graph.distances[c2][node]
        g1[d1][d2] = node

    points = dict()
    g2 = [[0 for _ in range(side + 1)] for _ in range(side + 1)]
    for i in range(side + 1):
        for j in range(side + 1):
            g2[i][j] = g1[side + j - i][j + i]
            points[g2[i][j]] = (i, j)
    
    # for i in range(side + 1):
    #     print(" ".join([str(g2[i][j]) for j in range(side + 1)]))

    # rotate until you have the right coordintes
    
    # TODO: make the proper solution
    # while True:
    #     (x1, y1) = points["1"]
    #     (x2, y2) = points["2"]
    #     (x3, y3) = points["3"]
    # rotated = [list(row) for row in zip(*matrix[::-1])]

    # print("1", points["1"])
    # print("2", points["2"])
    # print("3", points["3"])
    # print("2026", points["2026"])

    return 2

def solve(input_data: str) -> Solution:
    graph = Graph(input_data)
    return Solution(
        part_1=part_one(graph),
        part_2=part_two(graph),
    )
