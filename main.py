import os
from collections import deque

name = next(os.scandir("/input")).name
tokens = iter(open("/input/" + name).read().split())
answers = []
for _ in range(int(next(tokens))):
    rows, cols = int(next(tokens)), int(next(tokens))
    width = cols + 2
    border = "#" * width
    grid = [border] + ["#" + next(tokens) + "#" for _ in range(rows)] + [border]
    grid = "".join(grid)
    start = grid.index("S")
    end = grid.index("E")
    distance = [-1] * len(grid)
    distance[start] = 0
    queue = deque([start])
    while queue:
        pos = queue.popleft()
        for step in (1, -1, width, -width):
            neighbor = pos + step
            if grid[neighbor] != "#" and distance[neighbor] < 0:
                distance[neighbor] = distance[pos] + 1
                queue.append(neighbor)
    answers.append(str(distance[end]))

with open("/output/" + name[:-2] + "out", "w") as file:
    file.write("\n".join(answers) + "\n")
