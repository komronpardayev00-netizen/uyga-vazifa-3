ball = int(input("balni kirting:   "))

if ball >= 90:
    baho = 5

elif ball >= 70:
    baho = 4

elif ball >= 50:
    baho = 3
elif ball >= 0:
    baho = "utaolmadiz"
    
else:
    baho = " bunaqa ball yuq"

print(f"{baho}")
    