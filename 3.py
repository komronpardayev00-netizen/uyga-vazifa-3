
sonlar = [12, 45, 23, 67, 89, 34]

eng_katta = sonlar[0]
ikkinchi = sonlar[0]

for son in sonlar:
    if son > eng_katta:
        ikkinchi = eng_katta
        eng_katta = son
    elif son > ikkinchi and son != eng_katta:
        ikkinchi = son

print("Eng katta son:", eng_katta)
print("Ikkinchi eng katta son:", ikkinchi)
