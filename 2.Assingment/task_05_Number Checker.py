'''
Task 5 — Number Checker (10 marks)
Take an integer from the user and check:
- Positive or negative
- Zero or non-zero
- Even or odd (only if non-zero)
Example:
Enter a number: 8
Positive number
Non-zero number
Even number

 '''
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
else:
    if num < 0:
        print("Negative number")
    else:
        print("Zero")

if num == 0:
    print("Zero number")
else:
    print("Non-zero number")

    if num % 2 == 0:
        print("Even number")
    else:
        print("Odd number")