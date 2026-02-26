def unit_converter():
    while True:
        print("\nWelcome to the unit converter")
        print("1. Convert cm to m")
        print("2. Convert m to cm")
        print("3. Quit")

        choice = int(input("Enter a choice: "))

        if choice == 3:
            print("Exiting...")
            break
        elif choice == 1:
            try:
                cm = float(input("Enter value in cm: "))
                m = cm/100
                print(f"The converted value is: {m}m")
            except ValueError:
                print("Please enter a numeric value")
        elif choice == 2:
            try:
                m = float(input("Enter value in m: "))
                cm = m*100
                print(f"The converted value is: {cm}cm")
            except ValueError:
                print("Please enter a numeric value")
        else:
            print("Please enter a valid choice(1,2 or 3)")

if __name__ == '__main__':
    unit_converter()



