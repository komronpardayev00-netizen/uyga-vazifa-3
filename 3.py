
s = input("1 gapni kirting  ").lower().split()

d =input("2 gapni kirting  ").lower().split()

a =set(s)
b =set(d)

yuq_suzlar = a.symmetric_difference(b)

print(sorted(yuq_suzlar))