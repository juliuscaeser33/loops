# Task 1
# The user types in two numbers. 
# Find the sum of all even, 
# odd numbers 
# and multiples of 9 in the specified range, 
# as well as arithmetic mean of each group.
num1=int(input("enter the number:"))
num2=int(input("enter the number:"))
even_sum=0
even_count=0
for i in range(num1,num2+1):
    if i%2==0:
        print(i)
for i in range(num1,num2+1):
    odd_sum=0
    
    odd_count=0
    if i%2!=0:
        print(i)
for i in range(num1,num2+1):
    if i%9==0:
        print(i)
for i in range(num1,num2+1):
    
# Task 1: Calculate sum and mean of even, odd, and multiples of 9 in a given range

# Get two numbers from the user
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

low = min(num1, num2)
high = max(num1, num2)


evens = []
odds = []
multiples_of_9 = []

for num in range(low, high + 1):
    if num % 2 == 0:
        evens.append(num)
    else:
        odds.append(num)
    if num % 9 == 0:
        multiples_of_9.append(num)

def compute_sum_and_mean(numbers):
    if numbers:
        total = sum(numbers)
        mean = total / len(numbers)
        return total, mean
    else:
        return 0, 0

even_sum, even_mean = compute_sum_and_mean(evens)
odd_sum, odd_mean = compute_sum_and_mean(odds)
mul9_sum, mul9_mean = compute_sum_and_mean(multiples_of_9)

print("\nResults:")
print(f"Sum of even numbers: {even_sum}, Mean: {even_mean}")
print(f"Sum of odd numbers: {odd_sum}, Mean: {odd_mean}")
print(f"Sum of multiples of 9: {mul9_sum}, Mean: {mul9_mean}")



# Task 2
# The user types in the length of a line and a symbol to fill the line.
#  Print a vertical line made out of the typed in symbol of the specified length.

# For instance, if the typed in number and symbol are 5 and %, the output will be as follows:

# %
# %
# %
# %
# %
# Ask the user for the length of the line
length = int(input("Enter the length of the line: "))

symbol = input("Enter the symbol to use: ")


for _ in range(length):
    print(symbol)


# Task 3
# The user types in numbers. 
# If the number is greater than 0, print "Your number is positive";
#  if it is less than zero, print "Your number is negative";
#  if it is equal to 0, print "Your number is equal to zero."
#  When the user types in 7, the program stops and prints "Good bye!"
num=int(input("enter the number:"))
if num>0:
    print("Your number is positive")
if num<0:
        print("Your number is negative")
if num==0:
    print("Your number is equal to zero")
else:
     if num==7:
          print("Good bye!")




# Task 4
# The user types in numbers. 
# The program must calculate their sum and find the maximum and minimum.
#  When the user types in 7, the program stops and prints "Good bye!".

# Sum, max, and min of entered numbers. Stop when user types 7.

# Initialize an empty list to store the numbers
numbers = []

while True:
    num = int(input("Enter a number (7 to stop): "))
    
    if num == 7:
        print("Good bye!")
        break
    else:
        numbers.append(num)


if numbers:
    total = sum(numbers)
    maximum = max(numbers)
    minimum = min(numbers)

    print("Sum:", total)
    print("Maximum:", maximum)
    print("Minimum:", minimum)
else:
    print("No numbers were entered.")
