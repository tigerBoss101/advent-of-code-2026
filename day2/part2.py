from collections import Counter

with open("day2.in") as file:
    data = file.read().strip()

counts = Counter(data)
colors_sorted = "rvbgyo"
colors = "roygbv"
res = ""
for color in colors_sorted:
    res += color * counts[color]
ptr = 0
dist = 0
for color in res:
    idx = colors.find(color)
    if idx <= ptr:
        idx += 6
    dist += (idx - ptr)
    ptr = idx % 6
print(dist)
