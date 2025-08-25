# Task 1
# Write a program that requests two integers x and y, 
# and then calculates and prints the value of x raised to the power of y.
# x=int(input("enter the number:"))
# y=int(input("enter the number:"))
# result=(x**y)
# print(f"{x} raised to the power of {y} is {result}")


# Task 2
# Count the number of integers in the range from 100 to 999 that have two identical digits.
# Task 2
# Count the number of integers in the range from 100 to 999 that have two identical digits.

count = 0

for number in range(100, 1000):

    digits = str(number)

    if digits[0] == digits[1] or digits[0] == digits[2] or digits[1] == digits[2]:
        count += 1

print(count)



# Task 3
# Count the number of integers in the range from 100 to 9999 that have different digits.
# Task: Count the number of integers from 100 to 9999 that have all different digits

count = 0

for number in range(100, 10000): 
    digits = str(number)
    if len(set(digits)) == len(digits): 
        count += 1

print(count)


# Task 4
# The user types in an integer value. 
# Remove all 3s and 6s from this integer and print it. 
# Task 4
# The user types in an integer value.
# Remove all 3s and 6s from this integer and print it.


number = input("Enter an integer: ")


filtered_number = ''
for digit in number:
    if digit not in ('3', '6'):
        filtered_number += digit


if filtered_number == '' or filtered_number == '-':
    print("Result: 0")
else:
    print("Result:", filtered_number)




