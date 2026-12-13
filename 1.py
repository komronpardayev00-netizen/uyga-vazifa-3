n = int(input("nechta son kirtasiz  "))

a = []

for i in range(n):
    son =int(input(f"{i + 1} soni kirting  "))
    a.append(son)

if len(a) != len(set(a)):
    print(" ha bor")

    tak = set()
    tek = set()
    for son in a:
        if son in tek:
            tak.add(son)

        else:
            tek.add(son)

    print(tak)
    
            
            
else:
    print("takrollangan son yuq")