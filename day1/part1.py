import math
from collections import Counter

with open("day1.in") as file:
    ids = file.read().splitlines()

counts = Counter(ids)
print(math.prod(int(k) for k, v in counts.most_common(3)))
