'''
Task 4 — Login Authentication (10 marks)
Write a program with these credentials:
correct_username = "admin"correct_password = "python123"

Requirements:
- Both correct → Login successful
- Username incorrect → Invalid username
- Username correct but password incorrect → Invalid password
Use nested if-else.

'''
correct_username = "admin"
correct_password = "1234"

username = input("Enter username:")
password = input("Enter password:")

if username == correct_username:
    if password == correct_password:
        print("Login Successfully")
    else:
        print("Invalid Password")
else:
    print("Invalid username")






