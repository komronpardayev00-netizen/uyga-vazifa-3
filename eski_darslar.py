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

n = int(input("nechta son kirtasiz  "))

# a = []

# for i in range(n):
#     son =int(input(f"{i + 1} soni kirting  "))
#     a.append(son)

# if len(a) != len(set(a)):
#     print(" ha bor")

#     tak = set()
#     tek = set()
#     for son in a:
#         if son in tek:
#             tak.add(son)

#         else:
#             tek.add(son)

#     print(tak)
    
            
            
# else:
#     print("takrollangan son yuq")

s = ["ali", "mumin", "dilish", "bobur",  "akbar"]

# d = ["mahmud", "jasur", "dilish", "elbek", "ali"]

# a  = set(s)
# b = set(d)

# print(f"birinchi guruh uqvchilari {a} jami uquvchilar son esa ",len(a))

# print(f"ikkinch guruh uquvchilaari {b} jami uquvchilar son esa", len(b))

# print(a.intersection(b),"2la guruhda hamm uqiydigan bolalar")
# #union qushimchani suniy intelikdan oldim qolgani uzim ishla gan man
# barchasi = a.union(b)
# print(f"jami noyob uquvchila({len(barchasi)})", barchasi)



# s = input("1 gapni kirting  ").lower().split()

# d =input("2 gapni kirting  ").lower().split()

# a =set(s)
# b =set(d)

# yuq_suzlar = a.symmetric_difference(b)

# print(sorted(yuq_suzlar))

s = input("gap kirting  ").lower()

# b = {"a","e","u", "i","o"}


# a= set(s)


# aa= a.intersection(b)

# iu =b.difference(aa)

# print("gapda uchraga unlilar soni", len(aa))
# print("gapda uchragan unlilar",sorted( aa))
# print("gapda ishlatilmagan unlilar", sorted(iu))

# royxat = [3, 1, 3, 2, 1]

# korilgan = set()
# natija = []

# for son in royxat:
#     if son not in korilgan:
#         korilgan.add(son)
#         natija.append(son)

# print(natija)  

# a ={"ism": "komron", "familya": "pardayev", "yosh": "17da", "shahar": "toshkent",}

# while True:
#     s = int(input("1 ism  \n2. familiya \n3. yoshi \n4. shahar  \n"))
    
#     if s == 1:
#         print(f"uning ismi  {a['ism']}")

#     elif s ==2:
#         print(f"uning familyasi   {a['familya']}")

#     elif s==3:
#         print(f"gning yoshi  {a['yosh']}")

#     elif s==4:
#         print(f"uning qaysi shaharda turoshi  {a['shahar']}")
    
#     else:
#         print("xato")
        
# me ={"somsa ": 9000, "osh ": 35000, "lagmon": 30000,}
# s = 0 
# ad = int(input("nechta toam zakaz qilasiz  "))

# for d in range(ad):
    
#     a =int(input("nima yeysiz,\n .  1 somsa\n2. osh\n3. lag'mon,  \n qaysini tanlaysiz"))
    
#     if a == 1:
#         print(f"sizni ovqatingiz {me['somsa ']}")
#         s +=me['somsa ']
#     elif a == 2:
#         print(f"sizning ovqatingiz  {me ['osh ']}",)
#         s+=me['osh ']
#     elif a == 3:
#         print(f"sizning ovqatingiz {me['lagmon']}")
#         a+=me['lagmon']
#     else:
#         print(me.get(a, "topilmadi unqa toam yuq"))

# print(f"jami suma {s}")
