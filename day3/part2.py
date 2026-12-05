from itertools import product

with open("day3.in") as file:
    grid = file.read().strip().splitlines()

# grid = """#######
# #######
# #######
# #######
# #######
# #######
# #######""".splitlines()

assert len(grid) == len(grid[0])
n = len(grid)
print(n**4)
count = 0
for x, y in product(range(n), repeat=2):
    for dx, dy in product(range(1, n - x), range(n - y)):
        points = [(x, y), (x + dx, y + dy), (x + dx - dy, y + dy + dx), (x - dy, y + dx)]
        for cur_x, cur_y in points:
            if min(cur_x, cur_y) < 0 or max(cur_x, cur_y) >= n:
                break
            if grid[cur_y][cur_x] != "#":
                break
        else:
            # print(x, y, dx, dy)
            count += 1

print(count)
