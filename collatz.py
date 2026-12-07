# Collatz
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
    print(f"Starting number: {sequence[0]}")
    print("Sequence:", sequence)
    print("Steps:", steps)
    
# Start and end
n = int(input("Start at: "))
lim = int(input("Stop at: "))
while n <= lim:
    collatz(n)
    n += 1
