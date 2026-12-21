amal= {
    "+": lambda a, b: a +b,
    "-": lambda a, b: a-b,
    "*": lambda a, b: a*b,
    "/": lambda a,b: a/b    

}

a =int(input("a = "))
s =input("amalni kirting: ")
b =int(input("b = "))

if s == "/" and a==0 and b==0:

    print("0 ga bulinish mukin mas")


elif s in amal:
    print("natija ", amal[s] (a, b))

else:
    print("bunday amal yuq")