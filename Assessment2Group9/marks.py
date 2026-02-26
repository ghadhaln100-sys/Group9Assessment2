mark1 = float(input("Enter mark1: "))
mark2 = float(input("Enter mark2: "))
mark3 = float(input("Enter mark3: "))

highest = mark1
lowest = mark1

if mark2 > highest:
    highest = mark2
if mark2 < lowest:
    lowest = mark2

if mark3 > highest:
    highest = mark3
if mark3 < lowest:
    lowest = mark3

print("The highest mark is", highest)
print("The lowest mark is", lowest)