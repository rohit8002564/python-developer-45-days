'''
Day 05 – Python Functions
New Topic: Scope of Variables (Local and Global Variables)
This is an important Python concept, especially when working with larger programs.
1. What is a variable scope?
Variable scope defines where a variable can be accessed in a Python program.

Python has two important variable scopes to understand first:
1. Local variables:  A variable created inside a function is called a local variable.
'''
# Example:
def student():
    name = "Rohit"
    print(name)

student()

# Global Variables:A variable created outside a function is called a global variable.

# Example:

name = "Rohit"

def student():
    print(name)

student()

print(name)