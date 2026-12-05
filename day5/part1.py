import re
from itertools import product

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

def process(step):
    global num
    for i, pattern in enumerate(patterns):
        reg = re.fullmatch(pattern, step)
        if reg is None:
            continue
        nums = reg.groups()
        # print(nums)
        if i == 0:
            num = int(str(num) + nums[0])
        elif i == 1:
            num *= int(nums[0])
        elif i == 2:
            num //= int(nums[0])
        elif i == 3:
            num = int(str(num).replace(nums[0], nums[1]))
        elif i == 4:
            num = int(oct(num)[2:])
        elif i == 5:
            num = 0 if num < 10 else int(str(num)[:-1])

res = set()

for j in range(4):
    for select in product(steps, repeat=j):
        num = 0
        for step in select:
            process(step)
        res.add(num)

print(sum(res))
