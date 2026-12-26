amalar = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b
}

try:
    a = int(input("a "))
    amal = input("(+, -, *, /): ")
    b = int(input("b "))

    if amal in amalar:
        natija = amallar[amal](a, b)
        print( natija)
    else:
        print("Noto'g'ri amal ")

except ValueError:
    print("Faqat son kirting ")
except ZeroDivisionError:
    print("0 ga bo'lin maydi")
