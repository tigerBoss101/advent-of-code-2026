import re
from collections import defaultdict

with open("day7.in") as file:
    instructions = file.read()

# instructions = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B"""

exact_pattern = re.compile(r"(\w+) is at ([\+\-]?\d+),([\+\-]?\d+)")
offset_pattern = re.compile(r"(\w+) is ([\+\-]?\d+),([\+\-]?\d+) from (\w+)")
mid_pattern = re.compile(r"(\w+) is between (\w+) and (\w+)")
adj = defaultdict(list)
info = {}

for line in instructions.splitlines():
    match = exact_pattern.fullmatch(line)
    if match is not None:
        node, x, y = match.groups()
        info[node] = (int(x), int(y))

    match = offset_pattern.fullmatch(line)
    if match is not None:
        node, dx, dy, ref = match.groups()
        adj[node].append(ref)
        info[node] = (int(dx), int(dy))

    match = mid_pattern.fullmatch(line)
    if match is not None:
        node, ref1, ref2 = match.groups()
        adj[node].extend([ref1, ref2])

target = "SHOVEL"

def dfs(node):
    # print(node)
    if len(adj[node]) == 0:
        return info[node]
    elif len(adj[node]) == 1:
        diff = info[node]
        ref = adj[node][0]
        dfs(ref)
        info_ref = info[ref]
        res = (diff[0] + info_ref[0], diff[1] + info_ref[1])
        info[node] = res
        return res
    elif len(adj[node]) == 2:
        ref1, ref2 = adj[node]
        dfs(ref1)
        dfs(ref2)
        info_ref1 = info[ref1]
        info_ref2 = info[ref2]
        res = ((info_ref1[0] + info_ref2[0]) // 2, (info_ref1[1] + info_ref2[1]) // 2)
        info[node] = res
        return res
    else:
        raise ValueError("This shouldn't have happened")

print(dfs(target))
