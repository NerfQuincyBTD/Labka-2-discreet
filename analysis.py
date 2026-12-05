import time
import matplotlib.pyplot as plt
from lab import (
    iterative_adjacency_dict_dfs,
    iterative_adjacency_matrix_dfs,
    iterative_adjacency_dict_bfs,
    iterative_adjacency_matrix_bfs,
)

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
        start = time.perf_counter()
        func(g, 0)
        times[k].append(time.perf_counter() - start)

for k in range(4):
    plt.plot(sizes, times[k], marker="o", label=names[k])
plt.xlabel("кількість вершин")
plt.ylabel("час, с")
plt.legend()
plt.savefig("graphs.png")
print(times)