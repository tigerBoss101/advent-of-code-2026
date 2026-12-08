import numpy as np
import re
import sympy
from collections import defaultdict
from PIL import Image, ImageDraw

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

target = "X"
eqs = []
params = defaultdict(list)

for eq in instructions.splitlines():
    match = exact_pattern.fullmatch(eq)
    if match is not None:
        node, x, y = match.groups()
        eq_num = len(eqs)
        eqs.append((0, (node,), (int(x), int(y))))
        params[node].append(eq_num)
    
    match = offset_pattern.fullmatch(eq)
    if match is not None:
        node, x, y, ref = match.groups()
        eq_num = len(eqs)
        eqs.append((1, (node, ref), (int(x), int(y))))
        params[node].append(eq_num)
        params[ref].append(eq_num)
    
    match = mid_pattern.fullmatch(eq)
    if match is not None:
        node, ref1, ref2 = match.groups()
        eq_num = len(eqs)
        eqs.append((2, (node, ref1, ref2)))
        params[node].append(eq_num)
        params[ref1].append(eq_num)
        params[ref2].append(eq_num)

vars = {target}
stack = [target]
while stack:
    cur = stack.pop()
    for eq_num in params[cur]:
        eq = eqs[eq_num]
        for node in eq[1]:
            if node in vars:
                continue
            stack.append(node)
            vars.add(node)
vars = list(vars)
idxs = {var: i for i, var in enumerate(vars)}

coef = np.zeros(len(vars))
x = np.array([])
y = np.array([])

stack = params[target]
seen = set(stack)
while stack:
    eq_num = stack.pop()
    eq = eqs[eq_num]

    coef_row = np.zeros(len(vars))
    if eq[0] == 0:
        coef_row[idxs[eq[1][0]]] = 1
        coef = np.vstack((coef, coef_row))
        x = np.append(x, [eq[2][0]])
        y = np.append(y, [eq[2][1]])
    elif eq[0] == 1:
        a, b = eq[1]
        dx, dy = eq[2]
        coef_row[idxs[a]] = 1
        coef_row[idxs[b]] = -1
        coef = np.vstack((coef, coef_row))
        x = np.append(x, [dx])
        y = np.append(y, [dy])
    elif eq[0] == 2:
        node, ref1, ref2 = eq[1]
        coef_row[idxs[node]] = 2
        coef_row[idxs[ref1]] = -1
        coef_row[idxs[ref2]] = -1
        coef = np.vstack((coef, coef_row))
        x = np.append(x, [0])
        y = np.append(y, [0])
    else:
        raise ValueError("what")
    
    for node in eq[1]:
        for eq_num in params[node]:
            if eq_num in seen:
                continue
            stack.append(eq_num)
            seen.add(eq_num)

coef = np.delete(coef, 0, axis=0)
coef = sympy.Matrix(coef)
x = sympy.Matrix(x)
y = sympy.Matrix(y)

target_idx = idxs[target]
symbols = sympy.symbols("a:" + str(len(vars)))

print(int(list(sympy.linsolve((coef, x), symbols))[0][target_idx]), end=",")
print(int(list(sympy.linsolve((coef, y), symbols))[0][target_idx]))
