
# Program to handle invalid password attempts

correct_password = 1234
max_attempts = 3
attempts = 0

while attempts < max_attempts:

    try:
        password = int(input("Enter your numeric password: "))

        if password == correct_password:
            print("Access Granted!")
            break

        else:
            attempts += 1
            print("Incorrect password!")
            print("Attempts remaining:", max_attempts - attempts)

    except ValueError:
        print("Invalid input! Please enter numbers only.")

else:
    print("Maximum attempts reached. Access Denied!")
