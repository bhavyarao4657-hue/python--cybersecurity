
password = input("Enter your password: ")

if len(password) < 8:
    print("Password Strength: Weak")
else:
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_special = True

    if has_upper and has_lower and has_digit and has_special:
        print("Password Strength: Strong")
    elif has_upper and has_lower and has_digit:
        print("Password Strength: Medium")
    else:
        print("Password Strength: Weak")
