'''
Task 1 — Student Grade Calculator (10 marks)
Write a program that:
1. Takes student name and marks as input.
2. Checks whether marks are between 0 and 100.
3. Displays the appropriate grade.
Marks	Grade
90–100	A
75–89	B
60–74	C
40–59	D
Below 40	Fail

Invalid marks should display Invalid marks.

'''

name = input("Enter your name: ")
marks = float(input("Enter your marks: "))

print("Student Name:", name)

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")