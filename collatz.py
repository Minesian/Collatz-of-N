# collatz
def collatz(n):
    steps = 0
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
        steps += 1
    print("Sequence:", sequence)
    print("Steps:", steps)
n = int(input("Enter a positive integer: " ))
if n <= 0:
    n = int(input("Please enter a positive integer: "))

collatz(n)

# redo
while True:
    again = input("Replay? (y/n): ")
    if again == "y":
        n = int(input("Enter a positive integer: " ))
        collatz(n)
    elif again == "n":
        print("Done.")
        break
    else:  
        print("Invalid input. Please enter 'y' or 'n'.")
