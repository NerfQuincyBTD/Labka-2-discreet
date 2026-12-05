from lab import (
    read_incidence_matrix,
    read_adjacency_matrix,
    read_adjacency_dict
)

def cycle_search(graph, representation: str) -> list:
    if isinstance(graph, dict):
        for key in graph:
            neighbours = [key]
    if isinstance(graph, list) and representation == "":
