'''
Day 03 – Lesson 4: Return Statement
Before we start, remember this distinction:
- print() displays information on the screen.
- return sends a value back to the code that called the function.
Let's understand this with examples.
'''
# 1. Using print()
def add(a, b):
    print(a+b)

result = add(10, 30)
print("Result:", result) # Why None? Because the function prints the sum but doesn't return a value.

# 2. Using return
print()
def add(a, b):
    return a+b

result = add(50, 30)
print("Result:", result) # Here, return sends 30 back to the variable result.

'''
# 3. Difference between print and return
print()	                                            return
Displays output                                    	Sends value back
Doesn't automatically provide a usable result	    Result can be stored in a variable
Used for displaying information	                    Used for calculations and reusable logic
'''

# Now let's practise Return Statements

'''Problem 01 – Square Calculator

Create a function that accepts a number and returns its square.

Expected output:
Square: 25'''

def square(number):
    return number * number

result = square(5)
print("Square:", result)

# Problem 02 – Employee Salary Calculator
'''
Create a function that accepts:
- Basic salary
- Bonus
Return the total salary.

Expected output:
Total Salary: 25000 '''

def calculate_salary(basic_salary, bonus):
    return basic_salary + bonus
result = calculate_salary(20000, 5000)
print("calculate_salary:", result)

# Problem 03 – Even or Odd
'''
Create a function that accepts a number and returns "Even" or "Odd".

Expected output:
Even
Odd '''


