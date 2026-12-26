import random 
try:
  test_cases = ["Login","Logout","Payment","Cart","Search"]
  select = int(input("Enter the no of Test cases:"))
  if 1<=select<=len(test_cases):
    print("valid Qty")
  else:
    raise ValueError("Invalid quqntities")
  
  print(random.sample(test_cases, select))

except ValueError as e:
  print(e)
finally:
  print("Execution Completed")