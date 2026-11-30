n = int(input("Enter a positive integer: "))

for i in range(1, n + 1):
    total = 0
    for j in range(1, i + 1):
        total += j
    print("Sum from 1 to", i, "is", total)