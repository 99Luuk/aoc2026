with open("day3.txt") as f:
    text = f.read()
    grid = text.splitlines()

count = 0

for r in range(len(grid)):
    for c in range(len(grid[r])):
        for s in range(1, len(grid)):
            if r + s >= len(grid) or c + s >= len(grid[r]):
                break
            if grid[r][c] == "#" and grid[r][c+s] == "#" and grid[r+s][c] == "#" and grid[r+s][c+s] == "#":
                count += 1

print(count)