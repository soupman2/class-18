try:
    a=int(input("enter numerator: "))
    b=int(input("enter divisor: "))
    print(a/b)
except ZeroDivisionError:
    print("divisor mustn't be '0'")
