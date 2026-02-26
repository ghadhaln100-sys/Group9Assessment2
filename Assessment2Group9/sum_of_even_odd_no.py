sum_of_even = 0
sum_of_odd = 0
for x in range(1, 6):
    if x % 2 == 0:
        sum_of_even += x
    else:
        sum_of_odd += x
print(f"sum of even numbers: {sum_of_even}")
print(f"sum of odd numbers: {sum_of_odd}")
