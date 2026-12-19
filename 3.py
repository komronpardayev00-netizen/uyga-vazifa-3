def d(a, n ):
    if n == 0:
        return 1
    return a * d(a,n-1)

print(d(2, 10))