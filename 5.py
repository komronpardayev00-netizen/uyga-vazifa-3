mahsu = {
    "olma": 25000,
    "banan": 30000,
    "tel":   210000,
    
}

arzonlar = filter(lambda narx: narx < 100000, mahsu.values())
jami = sum(arzonlar)

print( jami)
