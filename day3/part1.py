from itertools import combinations

with open("day3.in") as file:
    grid = file.read().strip().splitlines()

# grid = """#####
# #####
# #####
# #####
# #####""".splitlines()

assert len(grid) == len(grid[0])
n = len(grid)
count = 0
for x1, x2 in combinations(range(n), 2):
    for y1 in range(n - x2 + x1):
        y2 = y1 + (x2 - x1)
        if grid[y1][x1] == "#" and grid[y1][x2] == "#" and grid[y2][x1] == "#" and grid[y2][x2] == "#":
            count += 1

print(count)
