'''
ask 2 — ATM Withdrawal System
10 marks
Now submit your ATM program.

Remember:
- PIN = 1234
- Ask for the amount only if the PIN is correct.
- Amount up to ₹10,000 → successful.
- Above ₹10,000 → limit exceeded.
- Incorrect PIN → incorrect PIN message.
'''
pin = int(input("Enter your PIN:-"))
if pin == 1234:
    amount = int(input("Enter withdrawal amount:-"))

    if amount <= 10000:
        print("Withdrawal Successful")
    else:
        print("Daily withdrawal limit exceeded")
else:
    print("Incorrect pin")
