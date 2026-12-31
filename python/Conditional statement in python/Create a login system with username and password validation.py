username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "12345":
    print("Login successful")
elif username != "admin":
    print("Invalid username")
else:
    print("Invalid password")