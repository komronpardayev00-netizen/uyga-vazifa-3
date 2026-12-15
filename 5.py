a = ["ali", "vali", "ali", "dilish"]

s ={}

for d in a:
    if d in s:
        s[d]+=1

    else:
        s[d]= 1

print(s)