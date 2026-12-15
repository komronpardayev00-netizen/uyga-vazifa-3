a = {"choy": 3000, "non": 8000, "shashlik": 18000,}
q =0
s = int(input("nechta narsa olasiz \n"))
for qw in range(s):
    dd = int(input("1  choy\n2.  non\n3. shashlik  \n"))

    if dd == 1:
        print(f"{a['choy']}")
        q +=a['choy']
        
    elif dd ==2:
        print(f"{a['non']}")
        q+=a['non']

    elif dd ==3:
        print(f"{a['shashlik']}")
        q+=a['shashlik']

    else:
        print(a.get(4, "bunaqa ma'lumot yuq"))

print("jami",q)
        