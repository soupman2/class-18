try: 
    a=int(input("enter number: "))
    print(a)
except ValueError:
    print("user entered string value in integer input")