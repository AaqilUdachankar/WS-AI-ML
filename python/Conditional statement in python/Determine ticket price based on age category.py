age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")
elif age <= 5:
    print("Ticket is free")
elif age <= 12:
    print("Ticket price: Rs. 50")
elif age <= 59:
    print("Ticket price: Rs. 100")
else:
    print("Ticket price: Rs. 60")