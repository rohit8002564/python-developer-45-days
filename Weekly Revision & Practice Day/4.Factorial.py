''''
Coding Problem 4: Find the Factorial of a Number
1. What is factorial?
The factorial of a positive integer is the product of all positive integers from 1 up to that number.

Example: 5! = 120
'''
num = int(input("Enter a number which you want to calculate Factorial:-"))

prod = 1
for i in range(1, num+1):
    prod = prod * i
print(f"Factorial of {num} is {prod}")