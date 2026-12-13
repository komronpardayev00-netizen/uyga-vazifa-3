royxat = [3, 1, 3, 2, 1]

korilgan = set()
natija = []

for son in royxat:
    if son not in korilgan:
        korilgan.add(son)
        natija.append(son)

print(natija)  