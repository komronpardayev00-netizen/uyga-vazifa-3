from  functools import reduce

a = ["men ", "python ", "urganyapman"]

s = reduce(lambda x, j: x + j, a)

print(s)
