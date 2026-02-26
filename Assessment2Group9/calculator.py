while True:
    print("\n----Menu----")
    print("1. Add")
    print("2. Subtract")
    print("3. Exit")
    choice = int(input("Enter your choice(1-3): "))
    if choice == 3:
        print("Terminating program...")
        break
    elif choice in [1,2]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            if choice == 1:
                result = num1 + num2
                print(f"The sum is: {result}")
            else:
                result = num1 - num2
                print(f"The difference is: {result}")
        except ValueError:
            print("Please enter a numeric value")
    else:
        print("Invalid choice, please select 1-3")
