'''
Task: Employee Information System

Create a function with three parameters:
- name
- department
- salary
Your function should print all employee details.

Call the function in two ways:
1. Using positional arguments.
2. Using keyword arguments in a different order.
'''
def emp_info(name, department, salary):
    print("name:", name)
    print("department:", department)
    print("salary:", salary)

# 1. Using positional arguments.
emp_info("Harry", "IT", 25000)
print()
# 2. Using keyword arguments in a different order
emp_info(salary=25000, name="Harry", department="IT")

print()
'''
4. Next challenge – Positional + Keyword Arguments

Your tasks:
1. Call it using positional arguments.
2. Call it using keyword arguments in a different order.
3. Call it using a combination of positional and keyword arguments.
'''
def product_info(name, price, quantity):
    #print all details
    print("name:", name)
    print("price:", price)
    print("quantity:", quantity)

product_info(name = "mohit", price= 250, quantity= '2kg')

product_info(quantity='5kg', name='Rani', price=300)

product_info("Mobile", price=15000, quantity="3 units")