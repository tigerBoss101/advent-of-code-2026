import re

with open("day8.in") as file:
    config = file.read()

config = """Seed: abcde
Password start: 60
Password length: 8"""

config_pattern = re.compile(r"""Seed: (\w+)
Password start: (\d+)
Password length: (\d+)""")

seed, start, length = config_pattern.fullmatch(config).groups()
start = int(start)
length = int(length)

state = list(seed)
step = [0] * len(state)
ptr = 0
while len(state) < start + length - 1:
    sub = state[ptr:ptr * 2 + 1]
    state.extend(sub[::-1])
    ptr += 1
    step.extend([ptr] * ptr)
print("".join(state[start - 1: start - 1 + length]))
print("".join(state))
print("".join(hex(num)[2:] for num in step))
