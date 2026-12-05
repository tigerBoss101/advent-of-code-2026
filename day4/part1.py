import math

with open("day4.in") as file:
    lines = file.read().strip().splitlines()

# lines = ["??b?????"]

total = 0
for line in lines:
    pattern_len = 1
    while True:
        pattern = [""] * pattern_len
        for i in range(len(line)):
            sub_idx = i % pattern_len
            if line[i] != "?" and pattern[sub_idx] not in ("", line[i]):
                break
            if line[i] != "?":
                pattern[sub_idx] = line[i]
        else:
            total += pattern_len
            break
        pattern_len += 1

print(total)
