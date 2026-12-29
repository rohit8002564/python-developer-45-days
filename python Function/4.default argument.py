# Lesson 5: Default Arguments in Python
'''
1. What is a default argument?
A default argument is a value that a function automatically uses when we don't provide an argument during the function call.

In simple words:

If we don't pass a value, Python uses the default value. '''
# 2. Basic example
def student_info(name, age=21):
    print("Name:", name)
    print("Age:", age)

student_info("Rahul")

'''
Let's understand this code.
- name is a normal parameter.
- age=21 is a default parameter.
- We passed only "Rahul" during the function call.
- We didn't provide an age, so Python automatically used 21.
'''

print()
# 3. What happens if we provide both arguments?
def student_info(name, age=21):
    print("Name:", name)
    print("Age:", age)

student_info("Rahul", 25)