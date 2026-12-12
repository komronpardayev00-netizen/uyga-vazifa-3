ls = [2,4,-8,8,1,8]

n = len(ls)
is_sorted = False

while is_sorted == False:
    is_sorted = True
    for i in range(n-1):
        if ls[i] > ls[i+1]:
            ls[i], ls[i+1] = ls[i+1], ls[i]
            is_sorted = False
print(ls)
