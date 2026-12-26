import calculator as calc
from validation import validate_password, validate_username, validate_age
try:
  a = int(input("enter the value of a:"))
  b = int(input("enter the value of b:"))
  age = int(input("enter the age:"))
  password = input("enter password:")
  username = input("enter username")


  print(calc.add(a,b))
  print(calc.subtract(a,b))
  print(calc.divide(a,b))
  print(calc.multiply(a,b))
  print(validate_username(username))
  print(validate_age(age))
  print(validate_password(password))

except ValueError as e:
      print(e)
except ZeroDivisionError as e:
  print(e)

finally:
  print("Execution Completed")