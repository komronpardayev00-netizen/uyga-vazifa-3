s = ["ali", "mumin", "dilish", "bobur",  "akbar"]

d = ["mahmud", "jasur", "dilish", "elbek", "ali"]

a  = set(s)
b = set(d)

print(f"birinchi guruh uqvchilari {a} jami uquvchilar son esa ",len(a))

print(f"ikkinch guruh uquvchilaari {b} jami uquvchilar son esa", len(b))

print(a.intersection(b),"2la guruhda hamm uqiydigan bolalar")
#union qushimchani suniy intelikdan oldim qolgani uzim ishla gan man
barchasi = a.union(b)
print(f"jami noyob uquvchila({len(barchasi)})", barchasi)

