n = int(input("Son: "))

if n <= 1:
    print("Tub emas")
else:
    tub = True
    for i in range(2, n):
        if n % i == 0:
            tub = False
            break
    if tub:
        print("Tub son")
    else:
        print("Tub emas")