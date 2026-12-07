from collections import defaultdict, deque
from itertools import product

with open("day6.in") as file:
    conns = file.read()

lights = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

# conns = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""

# lights = {1: (11, 20), 2: (10, 22), 3: (12, 20)}

adj = defaultdict(list)

for line in conns.splitlines():
    first, others = line.split("-")
    for other in others.split(","):
        adj[int(first)].append(int(other))
        adj[int(other)].append(int(first))

N = int(len(adj) ** 0.5)
assert N ** 2 == len(adj)

def find_dist(start, end):
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        cur_node, cur_dist = queue.popleft()
        if cur_node == end:
            return cur_dist
        for neighbor in adj[cur_node]:
            if neighbor in seen:
                continue
            seen.add(neighbor)
            queue.append((neighbor, cur_dist + 1))

def get_cands(start, dist):
    x, y = start
    res = set()
    for i, sign_x, sign_y in product(range(dist + 1), (False, True), (False, True)):
        dx = i
        dy = dist - i
        if sign_x:
            dx *= -1
        if sign_y:
            dy *= -1
        res.add((x + dx, y + dy))
    return res

target = 2026

queue = deque(list(adj))
while True:
    cur = queue.popleft()
    cands = None
    for light in lights:
        dist = find_dist(cur, light)
        cur_cands = get_cands(lights[light], dist)
        cands = cur_cands if cands is None else cands & cur_cands
    if len(cands) > 1:
        queue.append(cur)
    else:
        cand = list(cands)[0]
        lights[cur] = cand
        if cur == target:
            break

print(lights[target])
