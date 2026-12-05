"""
Lab 2 template
"""

def read_incidence_matrix(filename: str) -> list[list[int]]:
    """
    :param str filename: path to file
    :returns list[list[int]]: the incidence matrix of a given graph
    """
    matrix = []
    edge = 0
    graph = read_adjacency_dict(filename)
    width = sum(map(len, graph.values()))
    for _ in range (len(graph)):
        matrix.append([0] * width)

    for key, values in graph.items():
        for value in values:
            matrix[value][edge] = 1
            matrix[key][edge] = -1
            edge += 1

    return matrix



def read_adjacency_matrix(filename: str) -> list[list[int]]:
    """
    :param str filename: path to file
    :returns list[list[int]]: the adjacency matrix of a given graph
    """
    matrix = []
    graph = read_adjacency_dict(filename)
    n = len(graph)
    for _ in range(n):
        matrix.append([0] * n)


    for key, values in graph.items():
        for value in values:
            matrix[key][value] = 1

    return matrix


def read_adjacency_dict(filename: str) -> dict[int, list[int]]:
    """
    :param str filename: path to file
    :returns dict[int, list[int]]: the adjacency dict of a given graph
    """
    graph = {}

    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.strip().split()
            if line[0].isdigit():
                if int(line[0]) not in graph:
                    graph[int(line[0])] = []
                graph[int(line[0])].append(int(line[-1].strip(";")))

    return graph

def iterative_adjacency_dict_dfs(graph: dict[int, list[int]], start: int) -> list[int]:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
    [0, 1, 2]
    >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
    [0, 1, 2, 3]
    """
    visited = []
    stack = [start]
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.append(vertex)
            stack.extend(reversed(graph[vertex]))
    return visited


def iterative_adjacency_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> iterative_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> iterative_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """
    visited = []
    stack = [start]
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.append(vertex)
            neighbors = []
            for num, val in enumerate(graph[vertex]):
                if val == 1:
                    neighbors.append(num)
            stack.extend(neighbors[::-1])
    return visited


def recursive_adjacency_dict_dfs(graph: dict[int, list[int]], start: int) -> list[int]:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
    [0, 1, 2]
    >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
    [0, 1, 2, 3]
    """
    visited = set()
    finished_order = []

    def dfs(variable):
        visited.add(variable)
        finished_order.append(variable)
        for value in graph[variable]:
            if value in visited:
                continue
            dfs(value)


    dfs(start)

    return finished_order


def recursive_adjacency_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """
    visited = set()
    finished_order = []

    def dfs(row):
        visited.add(row)
        finished_order.append(row)
        for index, item in enumerate(graph[row]):
            if item == 1 and index not in visited:
                dfs(index)

    dfs(start)

    return finished_order


def recursive_incidence_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """
    visited = set()
    finished_order = []

    def dfs(row):
        visited.add(row)
        finished_order.append(row)
        for index, item in enumerate(graph[row]):
            if item == -1:
                for other_vertex in range(len(graph)):
                    if graph[other_vertex][index] == 1 and other_vertex not in visited:
                        dfs(other_vertex)

    dfs(start)

    return finished_order


def iterative_adjacency_dict_bfs(graph: dict[int, list[int]], start: int) -> list[int]:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :param int start: start vertex of search
    :returns list[int]: the bfs traversal of the graph
    >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
    [0, 1, 2]
    >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
    [0, 1, 2, 3]
    """
    visited = []
    q = [start]
    while q:
        vertex = q.pop(0)
        if vertex not in visited:
            visited.append(vertex)
            q.extend(graph[vertex])
    return visited


def iterative_adjacency_matrix_bfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the bfs traversal of the graph
    >>> iterative_adjacency_matrix_bfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> iterative_adjacency_matrix_bfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """
    visited = []
    q = [start]
    while q:
        vertex = q.pop(0)
        if vertex not in visited:
            visited.append(vertex)
            neighbors = []
            for num, val in enumerate(graph[vertex]):
                if val == 1:
                    neighbors.append(num)
            q.extend(neighbors)
    return visited



def adjacency_matrix_radius(graph: list[list[int]]) -> int:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :returns int: the radius of the graph
    >>> adjacency_matrix_radius([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    1
    >>> adjacency_matrix_radius([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 1, 0, 0]])
    1
    """
    radius = None
    for i in range(len(graph)):
        visited = [i]
        q = [(i, 0)]
        biggest = 0
        while q:
            vertex, dist = q.pop(0)
            biggest = dist
            for j, val in enumerate(graph[vertex]):
                if val == 1 and j not in visited:
                    visited.append(j)
                    q.append((j, dist + 1))
        if len(visited) == len(graph):
            if radius == None or biggest < radius:
                radius = biggest

    return radius


def adjacency_dict_radius(graph: dict[int, list[int]]) -> int:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :returns int: the radius of the graph
    >>> adjacency_dict_radius({0: [1, 2], 1: [0, 2], 2: [0, 1]})
    1
    >>> adjacency_dict_radius({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: [1]})
    1
    """
    radius = None
    for i in graph:
        visited = [i]
        q = [(i, 0)]
        biggest = 0
        while q:
            vertex, dist = q.pop(0)
            biggest = dist
            for j in graph[vertex]:
                if j not in visited:
                    visited.append(j)
                    q.append((j, dist + 1))
        if len(visited) == len(graph):
            if radius == None or biggest < radius:
                radius = biggest

    return radius


def iterative_incidence_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the incidence matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> iterative_incidence_matrix_dfs([[-1, -1, 1, 0, 1, 0], [1, 0, -1, -1, 0, 1], [0, 1, 0, 1, -1, -1]], 0)
    [0, 1, 2]
    """
    graph_dict = {}
    for i in range(len(graph)):
        graph_dict[i] = []
    for j in range(len(graph[0])):
        from_vertex = to_vertex = None
        for i, row in enumerate(graph):
            if row[j] == -1:
                from_vertex = i
            if row[j] == 1:
                to_vertex = i
        graph_dict[from_vertex].append(to_vertex)
    return iterative_adjacency_dict_dfs(graph_dict, start)


def iterative_incidence_matrix_bfs(graph: list[list[int]], start: int) -> list[int]:
    """
    :param list[list[int]] graph: the incidence matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the bfs traversal of the graph
    >>> iterative_incidence_matrix_bfs([[-1, -1, 1, 0, 1, 0], [1, 0, -1, -1, 0, 1], [0, 1, 0, 1, -1, -1]], 0)
    [0, 1, 2]
    """
    graph_dict = {}
    for i in range(len(graph)):
        graph_dict[i] = []
    for j in range(len(graph[0])):
        from_vertex = to_vertex = None
        for i, row in enumerate(graph):
            if row[j] == -1:
                from_vertex = i
            if row[j] == 1:
                to_vertex = i
        graph_dict[from_vertex].append(to_vertex)
    return iterative_adjacency_dict_bfs(graph_dict, start)


def incidence_matrix_radius(graph: list[list[int]]) -> int:
    """
    :param list[list[int]] graph: the incidence matrix of a given graph
    :returns int: the radius of the graph
    >>> incidence_matrix_radius([[-1, -1, 1, 0, 1, 0], [1, 0, -1, -1, 0, 1], [0, 1, 0, 1, -1, -1]])
    1
    """
    graph_dict = {}
    for i in range(len(graph)):
        graph_dict[i] = []
    for j in range(len(graph[0])):
        from_vertex = to_vertex = None
        for i, row in enumerate(graph):
            if row[j] == -1:
                from_vertex = i
            if row[j] == 1:
                to_vertex = i
        graph_dict[from_vertex].append(to_vertex)
    return adjacency_dict_radius(graph_dict)

# 5 завдання
def cycle_search_dict(graph: dict) -> list:
    path = []
    on_path = set()
    cycles = []


    def search_neighbours(neighbours):
        start = path[0]
        for item in neighbours:
            if item == start:
                cycles.append(path + [start])
            if item not in on_path:
                path.append(item)
                on_path.add(item)
                search_neighbours(graph[item])
                last = path.pop()
                on_path.remove(last)

    for vertex in graph:
        neighbours = graph[vertex]
        path = [vertex]
        on_path = {vertex}
        search_neighbours(neighbours)

    original_cycles = []
    seen = set()
    for item in cycles:
        updated_cycle = item[:-1]
        msmallest = min(updated_cycle)
        position = updated_cycle.index(msmallest)
        updated_cycle = updated_cycle[position:] + updated_cycle[:position]
        cycle_key = tuple(updated_cycle)
        if cycle_key not in seen:
            seen.add(cycle_key)
            original_cycles.append(item)

    return original_cycles


def cycle_search_adjacency(graph: list) -> list:
    graph_dict = {}
    for indix, row in enumerate(graph):
        graph_dict.setdefault(indix, [])
        for index, value in enumerate(row):
            if value == 1:
                graph_dict[indix].append(index)

    return cycle_search_dict(graph_dict)


def cycle_search_incidence(graph: list) -> list:
    graph_dict = {}
    for index, row in enumerate(graph):
        graph_dict.setdefault(index, [])
        for indix, item in enumerate(row):
            if item == -1:
                for other_vertex in range(len(graph)):
                    if graph[other_vertex][indix] == 1:
                        graph_dict[index].append(other_vertex)

    return cycle_search_dict(graph_dict)

def run_analysis():
    import time
    import matplotlib.pyplot as plt

    sizes = [100, 200, 400, 800]
    names = ["DFS словник", "DFS матриця", "BFS словник", "BFS матриця"]
    times = [[], [], [], []]

    for n in sizes:
        matrix = [[0] * n for i in range(n)]
        graph = {i: [] for i in range(n)}
        for i in range(n):
            for j in (i + 1, i + 2):
                if j < n:
                    matrix[i][j] = 1
                    graph[i].append(j)
        funcs = [
            (iterative_adjacency_dict_dfs, graph),
            (iterative_adjacency_matrix_dfs, matrix),
            (iterative_adjacency_dict_bfs, graph),
            (iterative_adjacency_matrix_bfs, matrix),
        ]
        for k, (func, g) in enumerate(funcs):
            begin = time.perf_counter()
            func(g, 0)
            times[k].append(time.perf_counter() - begin)

    for k in range(4):
        plt.plot(sizes, times[k], marker="o", label=names[k])
    plt.xlabel("кількість вершин")
    plt.ylabel("час, с")
    plt.legend()
    plt.savefig("graphs.png")
    print(times)


if __name__ == "__main__":
    import doctest

    doctest.testmod()
