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

graph = [
    [ 0,  0,  0,  0,  0],
    [ 1, -1,  0,  0,  0],
    [ 0,  1, -1,  0,  1],
    [ 0,  0,  0,  1, -1]
]
print(cycle_search_incidence(graph))
