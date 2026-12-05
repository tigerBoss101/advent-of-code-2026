import re
from itertools import product
from collections import deque

with open("day5.in") as file:
    steps = file.read().split()

# steps = "[9] [*9] [/2] [1->9] [oct] [bksp]".split()

patterns = [
    r"\[(\d+)\]",
    r"\[\*(\d+)\]",
    r"\[\/(\d+)\]",
    r"\[(\d+)\->(\d+)\]",
    r"\[oct\]",
    r"\[bksp\]",
]

def process(step, num):
    next_num = 0
    for i, pattern in enumerate(patterns):
        reg = re.fullmatch(pattern, step)
        if reg is None:
            continue
        nums = reg.groups()
        # print(nums)
        if i == 0:
            next_num = int(str(num) + nums[0])
        elif i == 1:
            next_num = num * int(nums[0])
        elif i == 2:
            next_num = num // int(nums[0])
        elif i == 3:
            next_num = int(str(num).replace(nums[0], nums[1]))
        elif i == 4:
            next_num = int(oct(num)[2:])
        elif i == 5:
            next_num = 0 if num < 10 else int(str(num)[:-1])
        else:
            raise ValueError("wtf")
        return next_num if next_num < 10_000 else num

seen = {0}
queue = deque([0])
while queue:
    num = queue.pop()
    for step in steps:
        res = process(step, num)
        if res in seen:
            continue
        queue.append(res)
        seen.add(res)

print(sum(seen))
