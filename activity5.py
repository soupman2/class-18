try:
    x,y=eval(input("enter 2 numbers separated by a comma: "))
    print(x/y)
except ZeroDivisionError:
    print("second number is 0")
except SyntaxError:
    print("input has no comma")
except ValueError:
    print("input is not a numeral")
except:
    print("something is not right")
finally:
    print("it is done")
