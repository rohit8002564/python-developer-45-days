'''Let's start Day 04 – Python Functions: Positional and Keyword Arguments.

Today we'll learn one concept at a time. First, understand the concept, then dry-run the code, and finally solve a practical question.


Day 04 – Lesson 1: Positional Arguments
1. What are Positional Arguments?
Positional arguments are values passed to a function based on their position or order.

In simple words: Python matches arguments with parameters according to their position.'

Example:-
'''
def student_info(name, age, course):
    print("name:", name)
    print("Age:", age)
    print("course:", course)

student_info("Merlin", 20, "Python") # Python matches values according to their positions.
print()
# waht if we change the order
student_info(20, "Merlin", "Python")

# Why?

# Because Python follows the position, not the meaning of the values.
print()
'''
Lesson 2: Keyword Arguments
1. What are Keyword Arguments?
Keyword arguments are values passed to a function using parameter names.

In simple words: We specify which parameter should receive which value.

Example:
'''
def student_info(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student_info(age=22, course="Python", name="Rahul")

# Notice something?

# Even though we changed the order, Python assigned the correct values because we used parameter names.
'''
2. Difference between positional and keyword arguments

Positional Arguments	         Keyword Arguments
Based on position	             Based on parameter name
Order matters	                 Order doesn't matter
Values passed directly	         Parameter names are specified
'''
