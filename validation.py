def validate_age(age):
    if 18<=age<=60:
        return True
    else:
        raise ValueError("Please enter valid age")
def validate_password(password):
    if len(password)>=8:
        return True
    else:
        raise ValueError("Please enter valid key")
def validate_username(username):
    if 5<=len(username)<=15:
        return True

    else:
        raise ValueError("Please enter a valid username")
       