with open("day2.in") as file:
    data = file.read().strip()

# data = "vvvvvv"

dist = 0
colors = "roygbv"
ptr = 0
for cmd in data:
    idx = colors.find(cmd)
    if idx <= ptr:
        idx += len(colors)
    dist += idx - ptr
    ptr = idx % 6
print(dist)
