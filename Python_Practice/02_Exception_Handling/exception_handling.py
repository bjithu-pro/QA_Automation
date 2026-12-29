try:
    num1 = int(input("enter the num 1:"))
    num2 = int(input("enter the num 2:"))
    res = num1/num2
    print (res)
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("Execution completed")


