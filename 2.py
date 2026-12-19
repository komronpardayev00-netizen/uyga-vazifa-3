def i(a):
    if a == 1:
        return 1
    return a + i(a - 1)

print(i(100))