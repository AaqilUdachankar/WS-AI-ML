age = int(input("Enter your age: "))
eyesight = input("Is your eyesight normal? (yes/no): ")

if age >= 18 and eyesight.lower() == "yes":
    print("Eligible for driving license")
else:
    print("Not eligible for driving license")