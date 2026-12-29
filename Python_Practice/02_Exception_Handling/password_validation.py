try:
    password = input("enter the password:")
    if len(password) <8:
        raise ValueError("Password is too short")
    else:
        print("valid password")
except ValueError as e:
    print(e)


        
    