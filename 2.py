try:
    a=int(input("a  :"))
    amal=input("amal kriting")
    b=int(input("b :"))
 
    while True:

        if amal=="+":
            print(a+b)
            break
        elif amal=="-":
            print(a-b)
            break
        elif amal=="*":
            print(a*b)
            break
        elif amal=="/":
            print(a/b)
            break

except ValueError:
    print("Faqat son qabul qiladi !!!")
except ZeroDivisionError:
    print("o ga bolib bolmaydi :")
else:
    print("Natija :")
finally:
    print()
