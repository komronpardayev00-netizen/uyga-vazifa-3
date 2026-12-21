from functools import reduce

mahsulot={
    "Teefon": 200000,
    "Sichqoncha": 50000,
    "Klaviatura": 80000,
    "Monitor": 150000,
    "Quloqchin": 60000
 }

natija = reduce(lambda summa, x: x , list(filter(lambda x : x < 100000, mahsulot.values())), 0)

print(natija)
