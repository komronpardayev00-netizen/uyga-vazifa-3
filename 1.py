import math

def qollash(ls, f):
    new = []
    for i in ls:
        new.append(f(i))
    return new


f = abs
s = [-2,3]
print(qollash(s, f))
