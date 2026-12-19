def a(m,  h):
    s = 0
    for i in m :
        if i ==h:
            s +=1

    return s

f = input()
d = input()
print(a(f, d))