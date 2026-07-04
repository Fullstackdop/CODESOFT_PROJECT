print("Simple Calculator")

First_num = float(input("Enter the First Number: "))
Second_num = float(input("Enter the Second Number: "))

print("\nOperations:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Operation choose karo (1/2/3/4): ")

if choice == "1":
    result = First_num + Second_num
    print("Result =", result)

elif choice == "2":
    result = First_num - Second_num
    print("Result =", result)

elif choice == "3":
    result = First_num * Second_num
    print("Result =", result)

elif choice == "4":
    if Second_num != 0:
        result = First_num / Second_num
        print("Result =", result)
    else:
        print("Error: 0 se divide nahi kar sakte!")

else:
    print("Invalid Choice!")