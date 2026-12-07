from collections import defaultdict, deque

with open("day6.in") as file:
    conns = file.read()

# conns = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""

adj = defaultdict(list)

for line in conns.splitlines():
    first, others = line.split("-")
    for other in others.split(","):
        adj[int(first)].append(int(other))
        adj[int(other)].append(int(first))

edges = {node for node in adj if len(adj[node]) <= 3}

best_node = 0
best_dist = 0

for node in adj:
    if node in edges:
        continue
    seen = {node}
    queue = deque([(node, 0, node)])
    while queue:
        cur_node, cur_dist, root = queue.popleft()
        if cur_node in edges:
            if cur_dist > best_dist:
                best_node = root
                best_dist = max(best_dist, cur_dist)
            break
        for neighbor in adj[cur_node]:
            if neighbor in seen:
                continue
            seen.add(neighbor)
            queue.append((neighbor, cur_dist + 1, root))

# print(edges)
print(best_dist, best_node)
