
talabalar = [("Ali", 55), ("Vali", 99), ("Aziza", 77)]


print("Barcha talabalar:")
for ism, ball in talabalar:
    print(ism, "-", ball)


eng_yuqori = max(talabalar, key=lambda talaba: talaba[1])

print("\nEng yuqori ball egasi:")
print(eng_yuqori[0], "-", eng_yuqori[1])


jami = 0

for ism, ball in talabalar:
    jami += ball

ortacha = jami / len(talabalar)

print("O'rtacha ball:", ortacha)
