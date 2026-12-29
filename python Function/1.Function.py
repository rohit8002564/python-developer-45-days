'''
Lesson 1: What is a Function?
Simple definition:

A function is a block of reusable code that performs a specific task whenever we call it.

Let's understand with a real-world example.

Imagine you want to calculate the sum of two numbers multiple times.
'''
# without using function
a = 10
b = 20
print(a + b)

x = 30
y = 40
print(x + y)

p = 50
q = 60
print(p + q)

#with function
print()
def addition():
    a = 9
    b = 10
    print(a+b)
addition()
addition()
addition()

'''
Notice something important:
- def is used to define a function.
- addition is our function name.
- The indented code belongs to the function.
- addition() calls or executes the function.
Remember this concept
Define → Call → Execute
1. Define the function.
2. Call the function.
3. Python executes its code.
'''
print()
'''
Day 03 – Lesson 2: Types of Functions
Python functions are commonly divided into two categories.
1. Built-in Functions
These are functions already provided by Python. We can use them directly.

Examples:
'''
print("Hello")
len("Python")
type(100)
max(10, 20, 30)
min(10, 20, 30)
sum([10, 20, 30])

'''
Some outputs:
Hello
6
<class 'int'>
30
10
60
'''
print()

'''
2. User-defined Functions
These are functions that programmers create themselves using the def keyword.

Example:
'''
def welcome():
    print("Welcome to Python!")
welcome()

'''
Difference between them
Built-in	                    User-defined
Already available in Python   	Created by programmers
Example: print()	            Example: welcome()
Ready to use	                We defi
'''