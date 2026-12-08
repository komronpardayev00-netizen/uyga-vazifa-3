yil = int(input("yilni kitring:   "))

if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print("kasbiy yil")

else:
    print("kasbiy mas")