# Made by Minesian. Github: github.com/Minesian

# digit limit
import sys
sys.set_int_max_str_digits(0)
# WARNING: these numbers can get very large with large inputs and your pc may lag or crash. you can change 0 to any integer larger than 640 to put a limit.

# collatz
def collatz():
# variables and conditions
    try:
        n = int(input("Enter a positive integer: "))
    except ValueError:
        print("Invalid input. Enter a positive integer.")
        return
    
    if n <= 0:
        n = int(input("Invalid number. Enter a positive integer: "))

    steps = 0
    sequence = [n]

# calculations
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
        steps += 1

    print("Sequence:", sequence)
    print("Steps:", steps)

#redo
running = True

while running:

    collatz()

    while True:
        again = input("Replay? (y/n): ")
        if again == "y":
            break

        if again == "n":
            running = False
            print("Done.")
            break

        else:  
            print("Invalid input. Please enter 'y' or 'n'.")
