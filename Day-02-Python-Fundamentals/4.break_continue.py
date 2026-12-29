'''
1. break statement
The break statement immediately terminates the loop, even if the condition is still True.
'''
for i in range(1, 11):
    if i == 5:
        break
    print(i)

print()

'''
2. continue statement
The continue statement skips the current iteration and moves to the next iteration.
'''
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

'''
3. Difference between break and continue:-

    break	                      continue
Stops the entire loop	    Skips current iteration
Exits the loop	            Continues the loop
No further iterations	    Remaining iterations execute
'''
print()
# Print numbers from 1 to 10, but stop when the number reaches 7.
for i in range(1, 11):
    if i == 7:
        break
    print(i)