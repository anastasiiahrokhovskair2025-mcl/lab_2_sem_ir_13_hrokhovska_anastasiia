from collections import deque

with open("input.txt", "r") as f:
    h, w = map(int, f.readline().strip().split(","))
    x, y = map(int, f.readline().strip().split(","))
    new_color = f.readline().strip().replace("'", "").replace('"', '')

    x -= 1
    y -= 1

    grid = []
    for _ in range(h):
        line = f.readline().strip()
        line = line.replace("[", "").replace("]", "").replace("'", "")
        row = line.split(", ")
        grid.append(row)

if not (0 <= x < h and 0 <= y < w):
    print(" Помилка: координати поза межами")
    exit()

start_color = grid[x][y]

if start_color != new_color:
    queue = deque([(x, y)])

    while queue:
        i, j = queue.popleft()

        if grid[i][j] == start_color:
            grid[i][j] = new_color

            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ni, nj = i + dx, j + dy

                if 0 <= ni < h and 0 <= nj < w:
                    if grid[ni][nj] == start_color:
                        queue.append((ni, nj))

with open("output.txt", "w") as f:
    for row in grid:
        f.write(str(row) + "\n")

print("Результат:")
for row in grid:
    print(row)