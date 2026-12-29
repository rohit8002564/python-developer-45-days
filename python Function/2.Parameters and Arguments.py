'''
Day 03 – Lesson 3: Parameters and Arguments
1. Why do we need parameters?
Imagine you want to create a function that greets different people.
'''

# Without parameters, you might write:
def greet():
    print("Hello Merlin!")
greet()

''''
But what if you want to greet Rahul, Amit and Priya?

You would have to modify the function repeatedly.

Solution: Parameters and Arguments
'''

'''
2. What is a Parameter?
A parameter is a variable written inside the parentheses when defining a function.

Example: '''
print()

def greet(name):
    print("Hello", name)

greet("Rohit")

'''
Here:
- def → Defines a function.
- greet → Function name.
- name → Parameter.
- "Rohit" → Argument.
- greet("Rohit") → Function call.
'''

print()
'''
# 3. What is an Argument?
An argument is the actual value that we pass to a function when calling it.

Let's see another example: '''
def addition(a, b):
    print(a + b)

addition(10, 20)
addition(30, 40)
addition(50, 60)

print()
'''
Understand this carefully:
Parameter vs Argument
FUNCTION DEFINITION

def addition(a, b):
a = Parameter
b = Parameter


FUNCTION CALL

addition(10, 20)
10 = Argument
20 = Argument



Easy trick to remember:
- Parameter = Variable in function definition.
- Argument = Actual value passed during function call.
'''
print()

# 4. Multiple Parameters
# A function can have multiple parameters.

def student_details(name, age, course):
    print("names:", name)
    print("age:", age)
    print("course:", course)

student_details("Rohit", 23, "Python")

# 5. Practical example: Even or Odd
print()

def check_Number(num):
    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

check_Number(10)
check_Number(105)
check_Number(22)


# 6. Your practice exercise
'''
Problem 01 – Addition Function

Create a function named addition that accepts two parameters and prints their sum.

Expected output:
Enter first number: 10
Enter second number: 20
Sum: 30
'''
print()

def addition(a, b):
    print(a+b)
addition(10, 20)

# Input from user
print()

def add(a, b):
    print("Sum:", a + b)

num1 = int(input("Enter First Number:"))
num2 = int(input("Enter Second Number:"))

add(num1, num2)

# Problem 02 – Personal Greeting
''''
Create a function named greet that accepts a person's name and prints:
Hello Rohit, welcome to Python programming!'''

def greet(name):
    print(f"Hello {name}, welcome to Python programming!")

greet("Rohit")

# Problem 03 – Employee Information
'''
Create a function that accepts three parameters:
- Name
- Emp_id
- Process_name
Print all three details '''
print()

def employee_info(name, emp_id, process_name):
    print("Name:", name)
    print("Employee ID:", emp_id)
    print("Process Name:", process_name)

employee_info("Merlin", 6269, "IT_Engg")
employee_info("Rk", 658)