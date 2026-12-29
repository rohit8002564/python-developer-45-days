'''Day 04 – Python Functions
Lesson 2: Variable-Length Arguments (*args and **kwargs)
Before learning, remember:

In our previous lessons, we created functions with a fixed number of parameters.
def addition(a, b):
    return a + b

print(addition(10, 20))

Output:
30

But what if we want to add 2, 5, 10 or even 20 numbers?

Should we create a separate function for every situation? No!

That's where variable-length arguments help us.
'''
# 1. What are *args?
'''*args allows a function to accept multiple positional arguments without knowing their exact number in advance.

Example:'''
def addition(*args):
    print(args)

addition(10,20,30) # output: (10,20,30)
'''Notice something important!

Python collects all the positional arguments into a tuple.

How does it work?

addition(10, 20, 30)

*args

args = (10, 20, 30)

TUPLE'''

#2. Practical example – Sum of multiple numbers
def addition(*agrs):
    total = 0

    for num in agrs:
        total = total + num

    return total

print(addition(10, 20))
print(addition(10, 20, 30))
print(addition(10, 20, 30, 40, 50))
#One function can now handle different numbers of arguments!
print()
#3. What are **kwargs?
'''**kwargs allows a function to accept multiple keyword arguments.

Python collects these arguments into a dictionary.

Example:'''
def student_info(**kwargs):
    print(kwargs)

student_info(name="Rohit", age=24, course="Python")

# 4. Practical example – Employee information
print()
def employee_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

employee_info(
    name="Rohit",
    department="IT",
    salary=25000,
    experience="Fresher"
)

print()

# The task is to calculate the average
def calculate_average(*args):
    total = 0

    for num in args:
        total += num

    Avg = total / len(args)

    return Avg
print(calculate_average(20, 30))