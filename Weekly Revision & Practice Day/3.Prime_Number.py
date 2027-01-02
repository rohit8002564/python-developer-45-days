'''
Coding Problem 3: Check Whether a Number Is Prime.
What is a prime number?
A prime number is a number greater than 1 that has exactly two factors: 1 and itself.

Examples:
- 2 → Prime
- 3 → Prime
- 4 → Not prime (divisible by 2)
- 7 → Prime
- 9 → Not prime (divisible by 3)
Your task
Write a Python program that:
1. Takes an integer from the user.
2. Checks whether it is a prime number.
3. Prints "Prime number" or "Not a prime number".
Hint: Use a for loop, range(), and the modulo % operator.

Think about this: if num % i == 0, what does that tell you?

Try it independently first. Share your code, and we'll dry-run it together! 💪
'''
num = int(input("Enter a number:-"))

for i in range(2, num):
    if num % i == 0:
        print(f"{num} is not a prime number")
        break
else:
    print(f"{num} is a prime number")