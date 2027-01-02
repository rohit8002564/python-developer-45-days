'''
Write a Python program to find the largest among three numbers.
Enter first number: 25
Enter second number: 89
Enter third number: 40

Largest number is: 89
'''
# Take three numbers from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

# Assume the first number is the largest
largest = num1

# Compare second number
if num2 > largest:
    largest = num2

# Compare third number
if num3 > largest:
    largest = num3

# Display the largest number
print("Largest number is:", largest)