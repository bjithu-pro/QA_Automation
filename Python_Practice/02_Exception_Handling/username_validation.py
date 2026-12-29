try:
    username = input("Enter Username:")
    l = len(username)
    if l <5 or l>15:
        raise ValueError("Invalid Username")
    else:
        print("valid username")
except ValueError as e:
    print(e)