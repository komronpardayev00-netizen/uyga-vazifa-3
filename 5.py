ls = [2,4,8,8,4,8]

ls2 = []

for element in ls:
    if element not in ls2:
        ls2.append(element)
print(ls2)
