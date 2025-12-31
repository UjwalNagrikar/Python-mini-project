print("Addition       1")
print("Subtraction    2")
print("Multiplication 3")
print("Division       4")

choice = int(input("Enter your choice: "))

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if choice == 1:
    print("Sum:", a + b)

elif choice == 2:
    print("Subtraction:", a - b)

elif choice == 3:
    print("Multiplication:", a * b)

elif choice == 4:
    if b != 0:
        print("Division:", a / b)
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid choice. Please select 1–4.")
