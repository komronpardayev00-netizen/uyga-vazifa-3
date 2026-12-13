s = input("gap kirting  ").lower()

b = {"a","e","u", "i","o"}


a= set(s)


aa= a.intersection(b)

iu =b.difference(aa)

print("gapda uchraga unlilar soni", len(aa))
print("gapda uchragan unlilar",sorted( aa))
print("gapda ishlatilmagan unlilar", sorted(iu))
