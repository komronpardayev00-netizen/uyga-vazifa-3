matin = "salom dunyo"

a ={}

for h in matin:
    if h in a:
        a[h]+=1

    else:
        a[h]=1

print(a)