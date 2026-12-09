'''
Task 3 — Electricity Bill Calculator (10 marks)
Write a program that takes electricity units as input.

Calculate the bill using these rates:
Units	Rate
First 100 units	₹5/unit
Next 100 units (101–200)	₹7/unit
Above 200 units	₹10/unit

For this assignment, use progressive billing: each rate applies only to the units in its range.

Example: 250 units:
- First 100 × ₹5 = ₹500
- Next 100 × ₹7 = ₹700
- Remaining 50 × ₹10 = ₹500
- Total = ₹1,700
'''

unit = float(input("Enter your units: "))

if unit <= 100:
    bill = unit * 5

elif unit <= 200:
    bill = (100 * 5) + (unit - 100) * 7

else:
    bill = (100 * 5) + (100 * 7) + (unit - 200) * 10

print("Total Electricity Bill: ₹", bill)


