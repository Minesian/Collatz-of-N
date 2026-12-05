def collatz(n):
    if n <= 0:
        print("number:")
        return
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
n = int(input("Number: " ))
collatz(n)