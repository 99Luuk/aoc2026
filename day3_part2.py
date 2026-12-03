with open("day3.txt") as f:
    text = f.read()
    grid = text.splitlines()

def is_tree(r, c):
    if r >= 0 and r < len(grid) and c >= 0 and c < len(grid[r]):
        return grid[r][c] == "#"


count = 0

for r in range(len(grid)):
    for c in range(len(grid[r])):
        for a in range(0, len(grid)):
            for b in range(1,len(grid)):
                if is_tree(r, c) == True and is_tree(r + a, c + b) == True and is_tree(r + a + b, c + b -a) == True and is_tree(r + b, c - a) == True:
                    count += 1
                    
print(count)