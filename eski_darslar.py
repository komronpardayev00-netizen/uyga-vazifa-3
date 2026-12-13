# n = int(input("Son: "))

# if n <= 1:
#     print("Tub emas")
# else:
#     tub = True
#     for i in range(2, n):
#         if n % i == 0:
#             tub = False
#             break
#     if tub:
#         print("Tub son")
#     else:
#         print("Tub emas")
# for i in range(1, 31):
#     if i % 3 == 0 and i % 5 ==0:
#         print("fizz buzz")

#     elif i % 3 == 0:
#         print("fizz")

#     elif i % 5 ==0:
#         print("buzz")

#     else:
#         print(i)
i =1
# yigndi = 0
# while True:
  

#     son =int(input("son kirting:   "))
    
#     if son == 0:
#         break
    
#     yigndi += son
#     i += 1
# print(yigndi)
# print(i)
# yil = int(input("yilni kitring:   "))

# if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
#     print("kasbiy yil")

# else:
#     print("kasbiy mas")
# ball = int(input("balni kirting:   "))

# if ball >= 90:
#     baho = 5

# elif ball >= 70:
#     baho = 4

# elif ball >= 50:
#     baho = 3
# elif ball >= 0:
#     baho = "utaolmadiz"
    
# else:
#     baho = " bunaqa ball yuq"

# print(f"{baho}")
    
# nuqta = tuple(map(float, input("x va y koordinatalarini kiriting: ").split()))

# x, y = nuqta

# masofa = (x**2 + y**2)**0.5

# print("Nuqta:", nuqta)
# print("X koordinata:", x)
# print("Y koordinata:", y)
# print("Koordinata boshidan masofa:  ", masofa)
# ls = [2,4,8,8,4,8]

# ls2 = []

# for element in ls:
#     if element not in ls2:
#         ls2.append(element)
# print(ls2)
# ls = [2,4,-8,8,1,8]

# n = len(ls)
# is_sorted = False

# while is_sorted == False:
#     is_sorted = True
#     for i in range(n-1):
#         if ls[i] > ls[i+1]:
#             ls[i], ls[i+1] = ls[i+1], ls[i]
#             is_sorted = False
# print(ls)

# sonlar = [12, 45, 23, 67, 89, 34]

# eng_katta = sonlar[0]
# ikkinchi = sonlar[0]

# for son in sonlar:
#     if son > eng_katta:
#         ikkinchi = eng_katta
#         eng_katta = son
#     elif son > ikkinchi and son != eng_katta:
#         ikkinchi = son

# print("Eng katta son:", eng_katta)
# print("Ikkinchi eng katta son:", ikkinchi)

# talabalar = [("Ali", 55), ("Vali", 99), ("Aziza", 77)]


# print("Barcha talabalar:")
# for ism, ball in talabalar:
#     print(ism, "-", ball)


# eng_yuqori = max(talabalar, key=lambda talaba: talaba[1])

# print("\nEng yuqori ball egasi:")
# print(eng_yuqori[0], "-", eng_yuqori[1])


# jami = 0

# for ism, ball in talabalar:
#     jami += ball

# ortacha = jami / len(talabalar)

# print("O'rtacha ball:", ortacha)
# a =[1,2,3,4,2,4,2,]

# print(len(a)   len(set(a)))


# m = input("matin   ")

# b = set(m)

# print(len(b), len(m))

# a =set()

# a.add("olma")
# a.add("nok")
# a.add("nok")
# a.add("asqw")
# a.discard("nok")
# print(sorted(a), len(a))



# a  = input("matin ")

# s ={"olma", "anor", "anjir", "uzum"}

# if a in s :
#     print("ha bor")

# else:
#     print("yuq ")

# a = {1,2,3,4,5,6}
# b = {5,6,7,8,9,10}

# print(a.difference(b))
# print(b.difference(a))

# print(a.intersection(b))
# print(b.intersection(a))
# print(a.symmetric_difference(b))

