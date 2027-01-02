'''Question 3: Bank Deposit Program together.

Your task
Create a Python program with these requirements:
1. Create a global variable balance = 5000.
2. Define a function deposit().
3. Use the global keyword.
4. Add ₹1000 to the existing balance.
5. Print the updated balance.
'''
# Global variable
balance = 5000

# function to deposit money
def deposit():

    global balance
    
    balance += 1000
    print("updated Balance:", balance)

deposit()
